class Solution:
    def isPalindrome(self, s: str) -> bool:
        c = ""
        
        for i in s.lower():
            if i.isalnum() == True:
                c += i
        n = len(c)
        i, j = 0, n-1
        
        while i <= j:
            if c[i] != c[j]:
                return False
            i += 1
            j -= 1 

        return True

        
    