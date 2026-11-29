class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        s = {}
        for i,n in enumerate(nums):
            value = target - n
            if value in s:
                return [s[value], i]
            else:
                s[n] = i 