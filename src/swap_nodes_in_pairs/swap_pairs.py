"""Swapping every adjacent pair of nodes in a singly linked list,
built from scratch, by actually relinking the nodes themselves
(not just copying their values) - a trailing single node, when the
list has an odd length, is left in place untouched, since there is
no partner to swap it with."""

from __future__ import annotations

from dataclasses import dataclass

__all__ = ["ListNode", "swap_pairs", "to_linked_list", "to_list"]


@dataclass
class ListNode:
    value: int
    next: "ListNode | None" = None


def to_linked_list(values: list[int]) -> ListNode | None:
    head: ListNode | None = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def to_list(head: ListNode | None) -> list[int]:
    values = []
    node = head
    while node is not None:
        values.append(node.value)
        node = node.next
    return values


def swap_pairs(head: ListNode | None) -> ListNode | None:
    """Returns the head of the list formed by swapping every
    adjacent pair of nodes in the list starting at `head` - node 1
    with node 2, node 3 with node 4, and so on. A trailing node
    with no partner (an odd-length list) is left in its original
    position.

    A dummy node before the real head is what lets the very first
    pair be swapped with the same logic as every other pair -
    without it, swapping the first two nodes would need to update
    an external `head` variable instead of some earlier node's
    `next` pointer, a genuinely different operation from every
    other swap in the list. `previous` always points to the node
    immediately before the pair currently being swapped, and is
    advanced to the second node of that pair (now in the first
    position after swapping) once the swap and relink are done,
    correctly setting up for the next pair.
    """
    dummy = ListNode(0, head)
    previous = dummy

    while previous.next is not None and previous.next.next is not None:
        first = previous.next
        second = first.next

        first.next = second.next
        second.next = first
        previous.next = second

        previous = first

    return dummy.next
