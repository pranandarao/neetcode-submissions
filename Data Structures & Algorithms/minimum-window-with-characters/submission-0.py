class Solution:
    def minWindow(self, s: str, t: str) -> str:
        d_t = dict()

        for i in t:
            d_t.setdefault(i, 0)
            d_t[i] += 1
        
        d_s = {i: 0 for i in d_t.keys()}
        
        have = 0
        need = len(d_t.keys())

        l = 0

        out = [-1, -1]
        outlen = float("inf")

        for r in range(len(s)):
            c = s[r]
            if c in d_s:
                d_s[c] += 1
                if d_s[c] == d_t[c]:
                    have += 1
            while have == need:
                # move the l pointer
                if r - l + 1 < outlen:
                    out = [l, r]
                    outlen = r - l + 1
                c_l = s[l]

                if c_l in d_s:
                    d_s[c_l] -= 1
                    if d_s[c_l] < d_t[c_l]:
                        have -= 1
                l += 1

        if outlen > 0:
            return s[out[0]: out[1] + 1]
        
        return ""
        