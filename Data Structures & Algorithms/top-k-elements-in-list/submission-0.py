class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_count = {}
        for num in nums:
            nums_count[num] = nums_count.get(num, 0 ) + 1
        nums_count = sorted(nums_count, key=nums_count.get, reverse=True)
        print(nums_count)
        return nums_count[:k]