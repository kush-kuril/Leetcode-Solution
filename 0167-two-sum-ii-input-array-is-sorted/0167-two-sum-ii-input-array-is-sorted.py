class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        d={}
        for i in range(len(nums)):
            rsum= target - nums[i]
            if rsum in d:
                return [d[rsum]+1,i+1]
            d[nums[i]]=i