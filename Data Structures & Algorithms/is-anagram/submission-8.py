class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_counts = {}
        t_counts = {}

        for char in s:
            s_counts[char] = 1 + s_counts.get(char, 0)

        for char in t:
            t_counts[char] = 1 + t_counts.get(char, 0)

        return s_counts == t_counts
