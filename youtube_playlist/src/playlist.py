"""
playlist.py
===========
YouTube-style playlist backed by a Doubly Linked List + Hashmap.

Data structures:
    - Doubly linked list: keeps track of PLAY ORDER. Each node has both
      `prev` and `next`, so inserting/removing/relinking a node is O(1)
      once the node has been located.
    - Hashmap (dict): value -> Node, gives O(1) lookup instead of having
      to walk the list from head to find a node by its value.

This combination is what makes `move()` (drag & drop reordering) cheap:
we find the node in O(1) via the hashmap, then only touch a handful of
pointers to relink it -- no shifting of elements like a plain list/array
would require.
"""

from typing import Optional, List


class Node:
    """A single playlist entry (e.g. one video)."""

    def __init__(self, value: str) -> None:
        self.value: str = value
        self.prev: Optional["Node"] = None
        self.next: Optional["Node"] = None


class Playlist:
    """
    A doubly-linked-list playlist with O(1) lookup via an internal hashmap.

    Capacity is capped at ``MAX_SIZE`` entries, mirroring a real playlist
    size limit.
    """

    MAX_SIZE = 10

    def __init__(self) -> None:
        self.head: Optional[Node] = None
        self.tail: Optional[Node] = None
        self.size: int = 0
        self._map: dict[str, Node] = {}

    # ------------------------------------------------------------------
    def insert(self, value: str, position: Optional[int] = None) -> bool:
        """
        Insert ``value`` into the playlist.

        Args:
            value: unique identifier for the entry (e.g. a video id/title).
            position: 0-based index to insert at. ``None`` appends to the end.

        Returns:
            True if the entry was inserted, False if rejected because the
            playlist is full, ``value`` already exists, or ``position`` is
            out of range.

        Complexity: O(1) when appending or inserting at the head/tail;
        O(k) when inserting at an arbitrary middle position `k`.
        """
        if self.size >= self.MAX_SIZE:
            return False
        if value in self._map:
            return False
        if position is not None and not (0 <= position <= self.size):
            return False

        new_node = Node(value)

        if self.head is None:
            # Empty playlist.
            self.head = self.tail = new_node
        elif position is None or position == self.size:
            # Append to the end.
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        elif position == 0:
            # Insert at the very front.
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        else:
            # Insert before the node currently occupying `position`.
            current = self._node_at(position)
            before = current.prev
            before.next = new_node
            new_node.prev = before
            new_node.next = current
            current.prev = new_node

        self._map[value] = new_node
        self.size += 1
        return True

    # ------------------------------------------------------------------
    def delete(self, value: str) -> bool:
        """
        Remove the entry identified by ``value``.

        Returns:
            True if removed, False if ``value`` was not found.

        Complexity: O(1) -- hashmap lookup + constant-time pointer relinking.
        """
        node = self._map.get(value)
        if node is None:
            return False

        if node.prev:
            node.prev.next = node.next
        else:
            self.head = node.next  # node was the head

        if node.next:
            node.next.prev = node.prev
        else:
            self.tail = node.prev  # node was the tail

        node.prev = node.next = None
        del self._map[value]
        self.size -= 1
        return True

    # ------------------------------------------------------------------
    def move(self, value: str, new_position: int) -> bool:
        """
        Move the entry identified by ``value`` to ``new_position``
        (0-based), simulating a drag & drop reorder.

        Returns:
            True if moved, False if ``value`` was not found or
            ``new_position`` is out of range.

        Complexity: O(k), where k is the distance walked to reach
        ``new_position``.
        """
        node = self._map.get(value)
        if node is None:
            return False
        if not (0 <= new_position < self.size):
            return False

        # Step 1: unlink node from its current spot.
        if node.prev:
            node.prev.next = node.next
        else:
            self.head = node.next
        if node.next:
            node.next.prev = node.prev
        else:
            self.tail = node.prev
        node.prev = node.next = None
        self.size -= 1  # temporarily shrink so _node_at's bounds stay correct

        # Step 2: re-insert node at new_position.
        if self.head is None:
            self.head = self.tail = node
        elif new_position == 0:
            node.next = self.head
            self.head.prev = node
            self.head = node
        elif new_position == self.size:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node
        else:
            current = self._node_at(new_position)
            before = current.prev
            before.next = node
            node.prev = before
            node.next = current
            current.prev = node

        self.size += 1
        return True

    # ------------------------------------------------------------------
    def display(self) -> List[str]:
        """
        Print the playlist in order (``[index] value``) and return the
        list of values in that same order.
        """
        values: List[str] = []
        current = self.head
        idx = 0
        while current:
            print(f"[{idx}] {current.value}")
            values.append(current.value)
            current = current.next
            idx += 1
        return values

    # ------------------------------------------------------------------
    def _node_at(self, position: int) -> Node:
        """Internal helper: walk from head to the node at ``position``."""
        current = self.head
        for _ in range(position):
            current = current.next
        return current


if __name__ == "__main__":
    playlist = Playlist()
    playlist.insert("Song A")
    playlist.insert("Song B")
    playlist.insert("Song C", position=1)
    print("Initial playlist:")
    playlist.display()

    print("\nAfter moving 'Song C' to position 0:")
    playlist.move("Song C", 0)
    playlist.display()

    print("\nAfter deleting 'Song B':")
    playlist.delete("Song B")
    playlist.display()