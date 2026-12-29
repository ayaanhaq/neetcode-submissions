class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        l=defaultdict(list)

        for i in strs:
            c=[0]*26
            for j in i:
                c[ord(j)-ord('a')]+=1
            l[tuple(c)].append(i)
        return list(l.values())