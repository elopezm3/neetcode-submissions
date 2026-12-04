class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {")": "(", "]": "[", "}": "{"}
        seen = []
        for l in s:
            print("l")
            print(l)
            if l in brackets:
                if seen != [] and brackets[l] == seen[-1]:
                    seen.pop()
                else:
                    return False
            else:
                seen.append(l)
            print("Seen")
            print(seen)
        return seen == []