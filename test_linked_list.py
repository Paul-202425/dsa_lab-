# test_linked_list.py
import pytest
from linked_list import LinkedList

def test_empty_init():
    ll = LinkedList()
    assert len(ll) == 0
    assert ll.is_empty()

def test_iterable_init_and_append():
    ll = LinkedList([1, 2])
    assert ll.to_list() == [1, 2]
    ll.append(3)
    assert ll.to_list() == [1, 2, 3]
    assert len(ll) == 3

def test_prepend_and_insert_middle():
    ll = LinkedList([2, 3])
    ll.prepend(1)
    assert ll.to_list() == [1, 2, 3]
    ll.insert(2, 2.5)
    assert ll.to_list() == [1, 2, 2.5, 3]

def test_insert_bounds():
    ll = LinkedList()
    with pytest.raises(IndexError):
        ll.insert(1, 99)  # > size
    ll.insert(0, 10)  # ok at head
    ll.insert(1, 20)  # ok at tail
    assert ll.to_list() == [10, 20]

def test_get_set_index_of():
    ll = LinkedList(["a", "b", "c"])
    assert ll.get(0) == "a"
    assert ll.get(2) == "c"
    with pytest.raises(IndexError):
        ll.get(3)
    ll.set(1, "B")
    assert ll.to_list() == ["a", "B", "c"]
    assert ll.index_of("B") == 1
    assert ll.index_of("x") == -1

def test_remove_and_remove_at():
    ll = LinkedList([1, 2, 3, 2])
    assert ll.remove(2)  # first 2
    assert ll.to_list() == [1, 3, 2]
    assert ll.remove_at(1) == 3
    assert ll.to_list() == [1, 2]
    with pytest.raises(IndexError):
        ll.remove_at(5)

def test_pop_front_and_underflow():
    ll = LinkedList([7])
    assert ll.pop_front() == 7
    assert len(ll) == 0
    with pytest.raises(IndexError):
        ll.pop_front()

def test_reverse():
    ll = LinkedList([1, 2, 3, 4])
    ll.reverse()
    assert ll.to_list() == [4, 3, 2, 1]
    ll.reverse()
    assert ll.to_list() == [1, 2, 3, 4]

def test_repr_and_iter():
    ll = LinkedList([1, 2])
    s = repr(ll)
    assert "LinkedList" in s
    assert list(iter(ll)) == [1, 2]
