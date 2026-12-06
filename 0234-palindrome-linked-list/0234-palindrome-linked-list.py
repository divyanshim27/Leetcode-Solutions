class Solution:
    def isPalindrome(self, head) -> bool:
        if head is None or head.next is None:
            return True

        # Find middle using slow and fast pointers
        slow = head
        fast = head
        while fast.next is not None and fast.next.next is not None:
            slow = slow.next
            fast = fast.next.next

        # Reverse second half in-place
        prev = None
        curr = slow.next
        while curr is not None:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        second_half = prev
        first_half = head
        is_pal = True

        # Compare first half and reversed second half
        p1 = first_half
        p2 = second_half
        while p2 is not None:
            if p1.val != p2.val:
                is_pal = False
                break
            p1 = p1.next
            p2 = p2.next

        # Restore second half
        prev = None
        curr = second_half
        while curr is not None:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        slow.next = prev

        return is_pal