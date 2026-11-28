# Problem: Product of Array Except Self
# LeetCode: 238
# Difficulty: Medium
# Language: Python
# Approach: Prefix and Suffix Product
# Time Complexity: O(n)
# Space Complexity: O(1) auxiliary space (excluding output)

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        result = [1] * n
        prefix = 1

        for i in range(n):
            result[i] = prefix
            prefix *= nums[i]

        suffix = 1
        for i in range(n - 1, -1, -1):
            result[i] *= suffix
            suffix *= nums[i]

        return result
