class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = dict()
        for i in strs:
            nd = [0] * 26
            for c in i:
                # print(ord(c) - 97)
                nd[ord(c) - 97] += 1
            d.setdefault(tuple(nd), [])
            d[tuple(nd)].append(i)
        out = []

        for i in d.values():
            out.append(i)
        return out
        