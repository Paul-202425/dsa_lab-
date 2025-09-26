# linked_list.py
from __future__ import annotations
from dataclasses import dataclass
from typing import Generic, Iterator, Optional, TypeVar

T = TypeVar("T")


@dataclass
class _Node(Generic[T]):
    value: T
    next: Optional["_Node[T]"] = None


class LinkedList(Generic[T]):
    """
    Singly linked list with O(1) head ops, O(n) random access.
    Methods are designed to be clear and testable for a DSA lab.
    """

    def __init__(self, iterable: Optional[Iterator[T]] = None) -> None:
        self._head: Optional[_Node[T]] = None
        self._size: int = 0
        if iterable is not None:
            for x in iterable:
                self.append(x)

    # --- Core helpers ---
    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        cur = self._head
        while cur:
            yield cur.value
            cur = cur.next

    def __repr__(self) -> str:
        return f"LinkedList([{', '.join(repr(x) for x in self)}])"

    def is_empty(self) -> bool:
        return self._size == 0

    # --- Insertion ---
    def prepend(self, value: T) -> None:
        """Insert at head. O(1)."""
        node = _Node(value, next=self._head)
        self._head = node
        self._size += 1

    def append(self, value: T) -> None:
        """Insert at tail. O(n) without tail pointer (kept simple for lab)."""
        node = _Node(value)
        if self._head is None:
            self._head = node
            self._size = 1
            return
        cur = self._head
        while cur.next:
            cur = cur.next
        cur.next = node
        self._size += 1

    def insert(self, index: int, value: T) -> None:
        """
        Insert before position index (0..size). O(n).
        """
        if index < 0 or index > self._size:
            raise IndexError("index out of range")
        if index == 0:
            self.prepend(value)
            return
        prev = self._node_at(index - 1)
        node = _Node(value, prev.next)
        prev.next = node
        self._size += 1

    # --- Access / Update ---
    def _node_at(self, index: int) -> _Node[T]:
        if index < 0 or index >= self._size:
            raise IndexError("index out of range")
        cur = self._head
        for _ in range(index):
            assert cur is not None  # for type checker
            cur = cur.next
        assert cur is not None
        return cur

    def get(self, index: int) -> T:
        """Return value at index. O(n)."""
        return self._node_at(index).value

    def set(self, index: int, value: T) -> None:
        """Overwrite value at index. O(n)."""
        self._node_at(index).value = value

    def index_of(self, value: T) -> int:
        """Return first index of value or -1 if not found. O(n)."""
        i = 0
        cur = self._head
        while cur:
            if cur.value == value:
                return i
            i += 1
            cur = cur.next
        return -1

    # --- Deletion ---
    def pop_front(self) -> T:
        """Remove and return head. O(1)."""
        if self._head is None:
            raise IndexError("pop from empty LinkedList")
        val = self._head.value
        self._head = self._head.next
        self._size -= 1
        return val

    def remove_at(self, index: int) -> T:
        """Remove value at index. O(n)."""
        if index < 0 or index >= self._size:
            raise IndexError("index out of range")
        if index == 0:
            return self.pop_front()
        prev = self._node_at(index - 1)
        assert prev.next is not None
        val = prev.next.value
        prev.next = prev.next.next
        self._size -= 1
        return val

    def remove(self, value: T) -> bool:
        """Remove first occurrence of value. Returns True if removed. O(n)."""
        if self._head is None:
            return False
        if self._head.value == value:
            self._head = self._head.next
            self._size -= 1
            return True
        prev = self._head
        cur = self._head.next
        while cur:
            if cur.value == value:
                prev.next = cur.next
                self._size -= 1
                return True
            prev, cur = cur, cur.next
        return False

    # --- Utilities ---
    def to_list(self) -> list[T]:
        return list(iter(self))

    def reverse(self) -> None:
        """In-place reverse. O(n)."""
        prev = None
        cur = self._head
        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        self._head = prev
