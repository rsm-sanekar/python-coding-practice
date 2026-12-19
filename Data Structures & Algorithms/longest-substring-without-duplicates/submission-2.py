class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        lst = set()
        left,cnt = 0,0
        for right,i in enumerate(s):
            while i in lst:
                lst.remove(s[left])
                left += 1
            lst.add(i)
            cnt = max(cnt,len(lst))
        return cnt