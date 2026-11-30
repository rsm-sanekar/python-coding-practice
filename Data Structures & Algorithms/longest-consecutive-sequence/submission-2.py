class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        longest,seq = 1,1

        if len(nums) == 0:
            return 0

        for num in nums:
            if num - 1 not in nums:
                seq = 1
                while num + seq in nums:
                    seq += 1
                longest = max(longest, seq)
        return longest

