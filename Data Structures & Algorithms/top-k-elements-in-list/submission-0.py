class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        s = {}
        for i in range(len(nums)):
            if nums[i] in s:
                s[nums[i]] += 1
            else:
                s[nums[i]] = 1
        
        sortedS = sorted(s,key = lambda x : s[x] , reverse = True)
        return sortedS[:k]
