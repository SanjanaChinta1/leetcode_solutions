# Problem: Find the Duplicate Number
# LeetCode: 287
# Difficulty: Medium
# Language: Python
# Approach: Floyd's Cycle Detection (Fast and Slow Pointers)
# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow = nums[0]
        fast = nums[0]

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        slow = nums[0]
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow
