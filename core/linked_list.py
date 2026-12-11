"""Singly Linked List implementation for dynamic participation tracking."""


class Node:
    """Single node storing a record payload and pointer to the next node."""

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """Singly linked list supporting O(n) append and full traversal."""

    def __init__(self):
        self.head = None

    def append(self, data) -> None:
        """Append a record to the tail of the list in O(n) time."""
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def to_list(self) -> list:
        """Traverse all nodes and return a Python list in O(n) time."""
        items = []
        current = self.head
        while current is not None:
            items.append(current.data)
            current = current.next
        return items
