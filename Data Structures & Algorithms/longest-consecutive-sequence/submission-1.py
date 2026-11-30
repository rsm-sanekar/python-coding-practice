class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = sorted(set(nums))
        longest,seq = 1,1
        if len(nums) == 0:
            return 0
        for i in range(1,len(s)):
            if s[i] - s[i-1] == 1:
                seq += 1
            else:
                seq = 1
            longest = max(longest, seq)
        return longest

