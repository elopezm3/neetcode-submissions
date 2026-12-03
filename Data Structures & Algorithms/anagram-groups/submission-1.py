class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grouped_anagrams = {}
        for string in strs:
            letters_count = self.buildLettersCount(string)
            grouped_anagrams[letters_count] = grouped_anagrams.get(letters_count, [])
            grouped_anagrams[letters_count].append(string)
        return list(grouped_anagrams.values())

    def buildLettersCount(self, string: str) -> tuple:
        letters_count = {}
        for i in range(len(string)):
            letters_count[string[i]] = letters_count.get(string[i], 0) + 1
        return tuple(sorted(letters_count.items()))