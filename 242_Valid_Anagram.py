# Problem: Valid Anagram
# LeetCode: 242
# Difficulty: Easy
# Language: Python
# Approach: Hash Set + Character Frequency
# Time Complexity: O(n²)
# Space Complexity: O(n)

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        for i in set(s):
            if s.count(i) != t.count(i):
                return False
        return True

# from collections import Counter

# class Solution:
#     def isAnagram(self, s: str, t: str) -> bool:
#         return Counter(s) == Counter(t)
