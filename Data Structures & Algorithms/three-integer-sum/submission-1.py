class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        output = set()
        for i in range(len(nums) - 2):
            target = -nums[i]
            l = i + 1
            r = len(nums) - 1
            while l < r:
                s = nums[l] + nums[r]
                if s > target:
                    r -= 1
                if s < target:
                    l += 1
                if s == target:
                    output.add((nums[i], nums[l], nums[r]))
                    r -= 1
                    l += 1


        return list(output)
