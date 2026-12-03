class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen_numbs = {}
        for i, n in enumerate(nums):
            obj = target - n
            if obj in seen_numbs:
                return [seen_numbs[obj], i]
            seen_numbs[n] = i