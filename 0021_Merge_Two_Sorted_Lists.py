# Problem: Merge Two Sorted Lists
# LeetCode: 21
# Difficulty: Easy
# Language: Python
# Approach: Iterative (Dummy Node + Two Pointers)
# Time Complexity: O(n + m)
# Space Complexity: O(1)

class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        cur = dummy = ListNode()

        while list1 and list2:
            if list1.val < list2.val:
                cur.next = list1
                list1, cur = list1.next, list1
            else:
                cur.next = list2
                list2, cur = list2.next, list2

        if list1 or list2:
            cur.next = list1 if list1 else list2

        return dummy.next
