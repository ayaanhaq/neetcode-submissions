class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        l=defaultdict(list)

        for i in strs:
            signature=[0]*26
            for j in i:
                signature[ord(j)-ord('a')]+=1
            l[tuple(signature)].append(i)
        return list(l.values())