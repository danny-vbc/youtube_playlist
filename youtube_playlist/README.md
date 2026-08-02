# YouTube-style Playlist (Doubly Linked List + Hashmap)

A small data-structures project implementing a YouTube-style playlist with
four operations: **insert**, **delete**, **move** (drag & drop reorder),
and **display**.

## Why this data structure?

| Operation | Plain array/list | Doubly Linked List + Hashmap (this repo) |
|---|---|---|
| Lookup by value | O(n) | **O(1)** via hashmap |
| Insert at head/tail | O(n) / O(1) | **O(1)** |
| Insert in the middle | O(n) (shift elements) | O(k) to reach position, then O(1) relink |
| Delete | O(n) (find + shift) | **O(1)** once found via hashmap |
| Move / reorder (drag & drop) | O(n) (remove + shift twice) | O(k) to reach new position, then O(1) relink |

The hashmap (`value -> Node`) removes the need to walk the list to find a
node by its value. The doubly linked list makes relinking (insert / delete /
move) a constant-time pointer operation once the node is located, instead
of shifting array elements.

Playlist capacity is capped at `Playlist.MAX_SIZE = 10`.

## Project structure

```
youtube-playlist/
├── src/
│   ├── __init__.py
│   └── playlist.py      # Node, Playlist class (insert/delete/move/display)
├── tests/
│   └── test_playlist.py # unittest test suite
├── conftest.py           # lets tests import the `src` package
├── README.md
└── .gitignore
```

## Usage

```python
from src.playlist import Playlist

playlist = Playlist()
playlist.insert("Song A")               # append
playlist.insert("Song B")
playlist.insert("Song C", position=1)   # insert at index 1

playlist.display()
# [0] Song A
# [1] Song C
# [2] Song B

playlist.move("Song C", 0)              # drag & drop to index 0
playlist.delete("Song B")
playlist.display()
# [0] Song C
# [1] Song A
```

Run the built-in demo directly:

```bash
python3 -m src.playlist
```

## Running the tests

```bash
python3 -m unittest discover -s tests -v
```

19 tests cover: empty/duplicate/full insert, head/tail/middle delete,
move to head/tail/middle, and doubly-linked-list pointer integrity after
a move.

## API

| Method | Signature | Returns |
|---|---|---|
| `insert` | `insert(value: str, position: int \| None = None) -> bool` | `True` on success, `False` if full / duplicate / bad position |
| `delete` | `delete(value: str) -> bool` | `True` on success, `False` if not found |
| `move` | `move(value: str, new_position: int) -> bool` | `True` on success, `False` if not found / bad position |
| `display` | `display() -> list[str]` | prints and returns the playlist in order |
