class Solution:
    def flatten(self, head):
        curr = head
        while curr is not None:
            if curr.child is not None:
                nxt = curr.next
                child = curr.child

                curr.next = child
                child.prev = curr
                curr.child = None

                tail = child
                while tail.next is not None:
                    tail = tail.next

                tail.next = nxt
                if nxt is not None:
                    nxt.prev = tail

            curr = curr.next
        return head
