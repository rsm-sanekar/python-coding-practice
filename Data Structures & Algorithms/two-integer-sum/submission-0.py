class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        s = {}
        for i in range(len(nums)):
            value = target - nums[i]
            if value in s:
                return [s[value], i]
            else:
                s[nums[i]] = i 