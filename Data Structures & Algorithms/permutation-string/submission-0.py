class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        w = len(s1)
        w_f = dict()
        for i in range(w):
            w_f.setdefault(s2[i], 0)
            w_f[s2[i]] += 1

        s1_f = dict()
        for i in s1:
            s1_f.setdefault(i, 0)
            s1_f[i] += 1

        if w_f == s1_f:
            return True
        
        for i in range(w, len(s2)):
            w_f[s2[i-w]] -= 1
            if w_f[s2[i-w]] == 0:
                del w_f[s2[i-w]]
            w_f.setdefault(s2[i], 0)
            w_f[s2[i]] += 1
            print(w_f)

            if w_f == s1_f:
                return True
        return False

        # print(s2[0:w], w_f)
        # print(s1, s1_f)