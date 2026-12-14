# Problem: Remove Nth Node From End of List
# LeetCode: 19
# Difficulty: Medium
# Language: Python
# Approach: Two Pointers + Dummy Node
# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(0, head)
        left, right = dummy, dummy

        for _ in range(n + 1):
            right = right.next

        while right:
            left = left.next
            right = right.next

        left.next = left.next.next
        return dummy.next
