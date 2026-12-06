class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseBetween(self, head, left: int, right: int):
        if head is None or left == right:
            return head

        dummy = ListNode(0, head)
        prev_before = dummy
        for _ in range(left - 1):
            prev_before = prev_before.next

        sub_start = prev_before.next
        prev = None
        curr = sub_start
        for _ in range(right - left + 1):
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        prev_before.next = prev
        sub_start.next = curr
        return dummy.next