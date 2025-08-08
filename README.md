# 🕰️ ChronoMap

**ChronoMap** is a **novel, time-aware key-value data structure** that brings together concepts from version control, time-series tracking, and snapshotting — in a way that’s both lightweight and intuitive.

Unlike traditional key-value stores, ChronoMap allows:

- Inserting values with **explicit timestamps**
- **Reconstructing exact past states**
- **Comparing temporal snapshots**
- Accessing the **entire history** of a key

This approach is unique because:

- It combines **versioning, time-travel, diffing, and concurrency safety** into a single, in-memory, developer-friendly API.
- Most databases or in-memory stores (like Redis, InfluxDB, etc.) offer only **partial** or **complex** implementations of these features — ChronoMap does it out of the box.

---

## 📦 Features

| Feature                 | Description                                                              |
| ----------------------- | ------------------------------------------------------------------------ |
| ⏱️ Time-based Insertion | Insert values with specific or current timestamps                        |
| 🔍 Historical Lookup    | Retrieve a key’s value at any given point in time                        |
| 📸 Snapshotting         | Freeze the state of the map at a moment in time                          |
| 🧾 Diffing              | Compare current state to a snapshot and get changed keys                 |
| 🧵 Thread Safety        | All operations are thread-safe via `RLock`                               |
| 🧠 History Tracking     | Inspect full change history of a key                                     |
| 🧪 Simple API           | Intuitive methods: `put()`, `get()`, `snapshot()`, `diff()`, `history()` |

---

## 📚 Description

ChronoMap is a custom in-memory data structure built for storing and retrieving key-value pairs along a timeline.

It was created to solve problems where:

- State **changes over time** need to be preserved
- You need to **reconstruct** past system states
- You want to know **what changed and when**

This makes it an excellent tool for versioning, auditing, configuration tracking, and more — with zero dependencies.

---

## 🛠️ Installation

No installation is required if you’re copying the file directly.

Or simply clone the project:

```bash
git clone https://github.com/Devansh-567/time-indexed-kv-algorithm-CHRONOMAP.git
cd cd time-indexed-kv-algorithm-CHRONOMAP
pip install -r requirements.txt
python chronomap.py
```

> Requires Python 3.7 or newer.

---

## 🚀 Usage Example

```python
from chronomap import ChronoMap
import time

cm = ChronoMap()

# Insert values
cm.put("name", "Alice")
cm.put("name", "Bob")
cm.put("score", 42)

# Take snapshot before changes
snap = cm.snapshot()

# Modify values later
time.sleep(1)
cm.put("name", "Charlie")
cm.put("score", 99)

# Time travel
print(cm.get("name", snap.snapshot_time))  # ➜ "Bob"
print(cm.get("name"))                      # ➜ "Charlie"

# See state at snapshot vs now
print("Snapshot:", snap.latest())          # ➜ {'name': 'Bob', 'score': 42}
print("Current:", cm.latest())             # ➜ {'name': 'Charlie', 'score': 99}

# Diff
print("Diff:", cm.diff(snap))              # ➜ {'name', 'score'}

# Full history
print("History for 'name':", cm.history("name"))
```

---

## 🧪 API Reference

### `put(key, value, timestamp=None)`

Inserts a value into the map. If no timestamp is provided, current time is used.

### `get(key, timestamp=None)`

Gets the value of a key at a specific time. If no time is provided, returns the most recent value.

### `snapshot()`

Returns a deep copy (snapshot) of the current map that won’t change over time.

### `diff(other_map)`

Returns a set of keys whose values differ between current map and the provided snapshot.

### `latest()`

Returns a dictionary of the latest value of each key.

### `history(key)`

Returns a list of `(timestamp, value)` pairs for a given key.

### `snapshot_time`

Returns the timestamp at which the snapshot was taken.

---

## 🎯 Applications

ChronoMap is useful in various domains:

### 🔧 Configuration Management

- Track settings or preferences over time.
- Roll back to previous configurations.
- Compare current vs past configurations.

### 🔍 Audit Logging

- Record data changes over time.
- Keep historical logs of key updates.
- Analyze what changed and when.

### 📈 Time-Series Data

- Store sensor readings or events with timestamps.
- Retrieve historical data precisely.

### 🧠 Stateful Applications

- Maintain snapshots of app state.
- Revert or compare system state for debugging or compliance.

---

## ⚖️ Comparison with Other Tools

| Feature                | ChronoMap | Redis       | InfluxDB | SQL Temporal Tables |
| ---------------------- | --------- | ----------- | -------- | ------------------- |
| Time-based KV Storage  | ✅        | ⚠️ (manual) | ✅       | ✅                  |
| Immutable Snapshots    | ✅        | ❌          | ❌       | ✅                  |
| State Diffing          | ✅        | ❌          | ❌       | ⚠️ (complex)        |
| In-Memory Performance  | ✅        | ✅          | ❌       | ❌                  |
| Lightweight & Portable | ✅        | ✅          | ❌       | ❌                  |
| Zero Dependencies      | ✅        | ❌          | ❌       | ❌                  |

---

## ⚙️ Design Details

- Internally uses a `dict` of `List[(timestamp, value)]` to store changes per key.
- Uses `bisect_right()` for efficient time-based lookups.
- Snapshotting uses `deepcopy` to ensure state isolation.
- Thread-safe with `threading.RLock` — supports concurrent reads/writes.

---

## 🧠 Future Ideas

- [ ] Add persistence layer (JSON or SQLite backend)
- [ ] TTL for automatic key expiry
- [ ] Async version with `asyncio`
- [ ] FastAPI wrapper for ChronoMap as a microservice

---

## 🤝 Contributing

Pull requests are welcome! If you have suggestions or improvements, feel free to open an issue or a PR.

---

## 📄 License

This project is licensed under the MIT License — see `LICENSE` file for details.

---

## 👤 Author

**Your Name**  
GitHub: [@Devansh-567](https://github.com/Devansh-567)  
Email: devansh.jay.singh@gmail.com

---
