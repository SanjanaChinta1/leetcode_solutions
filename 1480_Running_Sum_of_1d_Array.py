# Problem: Running Sum of 1d Array
# LeetCode: 1480
# Difficulty: Easy
# Language: Python
# Approach: Prefix Sum
# Time Complexity: O(n)
# Space Complexity: O(n)

class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        result = []
        runningsum = 0
        for i in range(len(nums)):
            runningsum += nums[i]
            result.append(runningsum)
        return result
