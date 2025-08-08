from bisect import bisect_right
from copy import deepcopy
from datetime import datetime
import threading
import time
from typing import Any, Optional, List, Tuple, Dict, Set


class ChronoMap:
    def __init__(self):
        self._store: Dict[Any, List[Tuple[float, Any]]] = {}
        self._lock = threading.RLock()
        self._snapshot_time: Optional[float] = None

    def _current_time(self) -> float:
        return datetime.utcnow().timestamp()

    def put(self, key: Any, value: Any, timestamp: Optional[float] = None) -> None:
        """
        Add a value for a key, optionally with a timestamp.
        If no timestamp is provided, the current time is used.
        """
        with self._lock:
            timestamp = timestamp or self._current_time()
            if key not in self._store:
                self._store[key] = []

            if self._store[key] and self._store[key][-1][0] > timestamp:
                # Inserting with an earlier timestamp — need to sort after append
                self._store[key].append((timestamp, value))
                self._store[key].sort(key=lambda x: x[0])
            else:
                self._store[key].append((timestamp, value))

    def get(self, key: Any, timestamp: Optional[float] = None) -> Optional[Any]:
        """
        Get the value of a key at a specific point in time.
        If no timestamp is provided, returns the most recent value.
        """
        with self._lock:
            if key not in self._store or not self._store[key]:
                return None

            versions = self._store[key]
            timestamp = timestamp or self._current_time()
            times = [entry[0] for entry in versions]
            index = bisect_right(times, timestamp) - 1

            return versions[index][1] if index >= 0 else None

    def snapshot(self) -> 'ChronoMap':
        """
        Create a snapshot of the current map state.
        The snapshot is a deep copy and won't reflect future changes.
        """
        with self._lock:
            snap = ChronoMap()
            snap._store = deepcopy(self._store)
            snap._snapshot_time = self._current_time()
            return snap

    def diff(self, other_map: 'ChronoMap') -> Set[Any]:
        """
        Compare this map with another (typically a snapshot).
        Returns the set of keys whose values have changed.
        """
        with self._lock:
            changed = set()
            all_keys = set(self._store.keys()) | set(other_map._store.keys())

            for key in all_keys:
                current_val = self.get(key)
                snapshot_val = other_map.get(key, other_map.snapshot_time)
                if current_val != snapshot_val:
                    changed.add(key)

            return changed

    def latest(self) -> Dict[Any, Any]:
        """
        Get the latest value for every key in the map.
        """
        with self._lock:
            return {key: versions[-1][1] for key, versions in self._store.items() if versions}

    def history(self, key: Any) -> List[Tuple[float, Any]]:
        """
        Return the full list of timestamped values for a given key.
        """
        with self._lock:
            return list(self._store.get(key, []))

    @property
    def snapshot_time(self) -> Optional[float]:
        """Timestamp of when the snapshot was taken."""
        return self._snapshot_time

    def __repr__(self) -> str:
        return f"ChronoMap(latest={self.latest()})"


# --- Example usage ---
if __name__ == "__main__":
    cm = ChronoMap()

    cm.put("name", "Alice")
    cm.put("name", "Bob")
    cm.put("score", 42)

    # Take a snapshot before further updates
    snap = cm.snapshot()

    # Simulate time passing
    time.sleep(1)

    cm.put("name", "Charlie")
    cm.put("score", 99)

    print("Value at snapshot time:", cm.get("name", snap.snapshot_time))   # ➜ Bob
    print("Current value:", cm.get("name"))                                # ➜ Charlie

    print("Snapshot state:", snap.latest())                                # ➜ {'name': 'Bob', 'score': 42}
    print("Current state:", cm.latest())                                   # ➜ {'name': 'Charlie', 'score': 99}

    print("Diff with snapshot:", cm.diff(snap))                            # ➜ {'name', 'score'}

    print("History for 'name':", cm.history("name"))                       # ➜ [(ts1, 'Alice'), (ts2, 'Bob'), (ts3, 'Charlie')]
