class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        d = {}

        for i in strs:
            l = i
            k = sorted(i)
            k = "".join(k)
            if k not in d:
                d[k] = []
            d[k].append(l)
        
        return list(d.values())

        