# Problem: Subarray Sum Equals K
# LeetCode: 560
# Difficulty: Medium
# Language: Python
# Approach: Prefix Sum + Hash Map
# Time Complexity: O(n)
# Space Complexity: O(n)

from typing import List

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = 0
        current_sum = 0
        d = {0: 1}

        for num in nums:
            current_sum += num
            diff = current_sum - k
            count += d.get(diff, 0)
            d[current_sum] = d.get(current_sum, 0) + 1

        return count
