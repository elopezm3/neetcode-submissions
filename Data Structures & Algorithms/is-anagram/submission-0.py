class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        letters_count_s = {}
        letters_count_t = {}
        for i in range(len(s)):
            letters_count_s[s[i]] = letters_count_s.get(s[i], 0) + 1
            letters_count_t[t[i]] = letters_count_t.get(t[i], 0) + 1
        return letters_count_s == letters_count_t
