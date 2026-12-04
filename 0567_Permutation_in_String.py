# Problem: Permutation in String
# LeetCode: 567
# Difficulty: Medium
# Language: Python
# Approach: Sliding Window + Hash Map (Counter)
# Time Complexity: O(n + m)
# Space Complexity: O(1) - limited character set

from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)
        if n > m:
            return False

        count1 = Counter(s1)
        count2 = Counter(s2[:n])

        for i in range(n, m):
            if count1 == count2:
                return True

            count2[s2[i - n]] -= 1
            if count2[s2[i - n]] == 0:
                del count2[s2[i - n]]

            count2[s2[i]] += 1

        return count1 == count2
