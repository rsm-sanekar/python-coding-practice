class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        n = len(s)
        a,b = 0, n-1
        while a <= b:
            s[a],s[b] = s[b],s[a]
            a += 1
            b -= 1
        