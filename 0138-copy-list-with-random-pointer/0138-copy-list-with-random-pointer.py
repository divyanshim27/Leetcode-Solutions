"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head is None:
            return None
        
        copies = {}
        curr = head
        
        # First pass: create copies of all nodes
        while curr is not None:
            copies[curr] = Node(curr.val)
            curr = curr.next
            
        curr = head
        
        # Second pass: assign next and random pointers
        while curr is not None:
            if curr.next is not None:
                copies[curr].next = copies[curr.next]
            if curr.random is not None:
                copies[curr].random = copies[curr.random]
            curr = curr.next
            
        return copies[head]
