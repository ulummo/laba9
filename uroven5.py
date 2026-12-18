class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def linked_sort(head):
    values = []
    current = head
    while current:
        values.append(current.value)
        current = current.next
    values.sort()
    dummy = Node(0)
    tail = dummy
    for v in values:
        tail.next = Node(v)
        tail = tail.next
    return dummy.next


def to_list(head):
    result = []
    while head:
        result.append(head.value)
        head = head.next
    return result


def from_list(values):
    dummy = Node(0)
    tail = dummy
    for v in values:
        tail.next = Node(v)
        tail = tail.next
    return dummy.next


if __name__ == "__main__":
    head = from_list([3, 1, 4, 1, 5, 9, 2, 6])
    sorted_head = linked_sort(head)
    print(to_list(sorted_head))
