class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen = {}
        if len(s) != len(t):
            return False
        for i in range(len(s)):
            if s[i] in seen:
                seen[s[i]] += 1
            else: 
                seen[s[i]] = 1
        for i in range(len(t)):
            if t[i] not in seen or seen[t[i]] == 0:
                return False
            else: 
                seen[t[i]] -= 1
        return True
            
            
