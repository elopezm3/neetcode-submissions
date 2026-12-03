class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen_numbs = {}
        for i in range(len(nums)):
            obj = target - nums[i]
            if obj in seen_numbs:
                return [seen_numbs[obj], i]
            seen_numbs[nums[i]] = i