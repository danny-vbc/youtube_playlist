"""
Unit tests for src/playlist.py

Run with:
    python -m unittest discover -s tests
"""

import unittest
from src.playlist import Playlist


class TestInsert(unittest.TestCase):
    def test_insert_into_empty(self):
        p = Playlist()
        self.assertTrue(p.insert("v1"))
        self.assertEqual(p.display(), ["v1"])

    def test_insert_appends_by_default(self):
        p = Playlist()
        p.insert("v1")
        p.insert("v2")
        p.insert("v3")
        self.assertEqual(p.display(), ["v1", "v2", "v3"])

    def test_insert_at_head(self):
        p = Playlist()
        p.insert("v1")
        p.insert("v2")
        p.insert("v3", position=0)
        self.assertEqual(p.display(), ["v3", "v1", "v2"])

    def test_insert_in_middle(self):
        p = Playlist()
        p.insert("v1")
        p.insert("v2")
        p.insert("v3", position=1)
        self.assertEqual(p.display(), ["v1", "v3", "v2"])

    def test_insert_rejects_duplicate(self):
        p = Playlist()
        p.insert("v1")
        self.assertFalse(p.insert("v1"))
        self.assertEqual(p.size, 1)

    def test_insert_rejects_when_full(self):
        p = Playlist()
        for i in range(Playlist.MAX_SIZE):
            self.assertTrue(p.insert(f"v{i}"))
        self.assertFalse(p.insert("overflow"))
        self.assertEqual(p.size, Playlist.MAX_SIZE)

    def test_insert_rejects_invalid_position(self):
        p = Playlist()
        p.insert("v1")
        self.assertFalse(p.insert("v2", position=5))


class TestDelete(unittest.TestCase):
    def test_delete_head(self):
        p = Playlist()
        p.insert("v1")
        p.insert("v2")
        p.insert("v3")
        self.assertTrue(p.delete("v1"))
        self.assertEqual(p.display(), ["v2", "v3"])
        self.assertIsNone(p.head.prev)

    def test_delete_tail(self):
        p = Playlist()
        p.insert("v1")
        p.insert("v2")
        p.insert("v3")
        self.assertTrue(p.delete("v3"))
        self.assertEqual(p.display(), ["v1", "v2"])
        self.assertIsNone(p.tail.next)

    def test_delete_middle(self):
        p = Playlist()
        p.insert("v1")
        p.insert("v2")
        p.insert("v3")
        self.assertTrue(p.delete("v2"))
        self.assertEqual(p.display(), ["v1", "v3"])

    def test_delete_only_element(self):
        p = Playlist()
        p.insert("v1")
        self.assertTrue(p.delete("v1"))
        self.assertIsNone(p.head)
        self.assertIsNone(p.tail)
        self.assertEqual(p.size, 0)

    def test_delete_nonexistent(self):
        p = Playlist()
        p.insert("v1")
        self.assertFalse(p.delete("does_not_exist"))
        self.assertEqual(p.size, 1)

    def test_delete_allows_reinsert_of_same_value(self):
        # regression test for the old `hash_map.remove()` bug
        p = Playlist()
        p.insert("v1")
        p.delete("v1")
        self.assertTrue(p.insert("v1"))
        self.assertEqual(p.display(), ["v1"])


class TestMove(unittest.TestCase):
    def test_move_to_head(self):
        p = Playlist()
        p.insert("v1")
        p.insert("v2")
        p.insert("v3")
        self.assertTrue(p.move("v3", 0))
        self.assertEqual(p.display(), ["v3", "v1", "v2"])
        self.assertIsNone(p.head.prev)

    def test_move_to_tail(self):
        p = Playlist()
        p.insert("v1")
        p.insert("v2")
        p.insert("v3")
        self.assertTrue(p.move("v1", 2))
        self.assertEqual(p.display(), ["v2", "v3", "v1"])
        self.assertIsNone(p.tail.next)
        self.assertIs(p.tail, p._map["v1"])

    def test_move_to_middle(self):
        p = Playlist()
        p.insert("v1")
        p.insert("v2")
        p.insert("v3")
        p.insert("v4")
        self.assertTrue(p.move("v4", 1))
        self.assertEqual(p.display(), ["v1", "v4", "v2", "v3"])

    def test_move_preserves_doubly_linked_integrity(self):
        p = Playlist()
        for v in ["v1", "v2", "v3", "v4"]:
            p.insert(v)
        p.move("v2", 3)
        # walk forward then backward, results must mirror each other
        forward = []
        node = p.head
        while node:
            forward.append(node.value)
            node = node.next
        backward = []
        node = p.tail
        while node:
            backward.append(node.value)
            node = node.prev
        self.assertEqual(forward, list(reversed(backward)))

    def test_move_nonexistent_value(self):
        p = Playlist()
        p.insert("v1")
        self.assertFalse(p.move("ghost", 0))

    def test_move_invalid_position(self):
        p = Playlist()
        p.insert("v1")
        p.insert("v2")
        self.assertFalse(p.move("v1", 5))


if __name__ == "__main__":
    unittest.main()