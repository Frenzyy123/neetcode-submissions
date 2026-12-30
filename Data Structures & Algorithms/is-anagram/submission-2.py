class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_freq = {}
        for char in s:
            if char not in s_freq:
                s_freq[char] = 0
            s_freq[char] += 1
        for char in t:
            if char not in s_freq:
                return False
            s_freq[char] -= 1
            if s_freq[char] < 0:
                return False
        for char in s_freq:
            if s_freq[char] != 0:
                return False
        return True