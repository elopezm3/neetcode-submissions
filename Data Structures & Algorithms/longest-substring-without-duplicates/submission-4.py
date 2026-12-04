class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        substring = ""
        largest_substring = ""
        for i in range(len(s)):
            letter = s[i]
            if letter not in substring:
                substring += letter
                if len(substring) > len(largest_substring):
                    largest_substring = substring
            else:
                last_seen_letter_idx = substring.index(letter)
                substring = substring[last_seen_letter_idx+1:] + letter
        return len(largest_substring)