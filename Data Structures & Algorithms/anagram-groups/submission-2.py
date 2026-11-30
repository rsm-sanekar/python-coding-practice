class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        for s in strs:
            k = sorted(s)
            i = "".join(k)
            if i in seen:
                seen[i].append(s)
            else:
                seen[i] = [s]
        return list(seen.values())