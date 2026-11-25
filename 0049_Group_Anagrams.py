# Problem: Group Anagrams
# LeetCode: 49
# Difficulty: Medium
# Language: Python
# Approach: Hash Map + Sorting
# Time Complexity: O(n * k log k)
# Space Complexity: O(n * k)

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        result = []
        mp = {}

        for i in strs:
            sorted_str = ''.join(sorted(i))
            if sorted_str in mp:
                result[mp[sorted_str]].append(i)
            else:
                mp[sorted_str] = len(result)
                result.append([i])

        return result
