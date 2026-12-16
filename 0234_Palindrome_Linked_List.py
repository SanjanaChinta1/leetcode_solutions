# Problem: Palindrome Linked List
# LeetCode: 234
# Difficulty: Easy
# Language: Python

# Approach 1: Convert to Array
# Time Complexity: O(n)
# Space Complexity: O(n)

class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        result = []
        while head:
            result.append(head.val)
            head = head.next
        return result == result[::-1]


# Approach 2: Find Middle + Reverse Second Half
# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def reverse(self, head: ListNode) -> ListNode:
        prev = None
        curr = head

        while curr:
            next_temp = curr.next
            curr.next = prev
            prev = curr
            curr = next_temp

        return prev

    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        slow = fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        rev = self.reverse(slow)

        while rev:
            if head.val != rev.val:
                return False
            head = head.next
            rev = rev.next

        return True
