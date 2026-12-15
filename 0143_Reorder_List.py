# Problem: Reorder List
# LeetCode: 143
# Difficulty: Medium
# Language: Python
# Approach: Find Middle + Reverse Second Half + Merge
# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        if not head or not head.next:
            return

        slow, fast = head, head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        curr = slow.next
        slow.next = None
        prev = None

        while curr:
            curr.next, prev, curr = prev, curr, curr.next

        head1, head2 = head, prev
        while head2:
            next1, next2 = head1.next, head2.next
            head1.next = head2
            head2.next = next1
            head1, head2 = next1, next2
