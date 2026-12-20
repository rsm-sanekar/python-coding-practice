class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n = len(s1)

        cnt1 = {}
        cnt2 = {}

        for x in s1:
            cnt1[x] = cnt1.get(x, 0) + 1

        end = 0
        start = 0

        while end < len(s2):
            cnt2[s2[end]] = cnt2.get(s2[end],0) + 1

            while end - start + 1> n:
                if cnt2.get(s2[start],0) != 0:
                    cnt2[s2[start]] -= 1
                
                start += 1
            check = True
            for k,v in cnt1.items():
                if cnt2.get(k,0) != v:
                    check = False
                    break

            if check:
                return True

            end += 1 

        return False 