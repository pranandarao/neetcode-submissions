class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        r = 0
        m = 0
        f = dict()
        f[s[0]] = 1
        while r < len(s):
            # sub = s[l:r+1]
            
            # print(l, r, sub, f)

            # Get the maximum count value
            max_count = max(f.values())
            t = r - l + 1 - max_count
            if t <= k:
                m = max(m, r - l + 1)
                r += 1
                if r >= len(s):
                    break
                if s[r] in f:
                    f[s[r]] += 1
                else:
                    f[s[r]] = 1
            else:
                f[s[l]] -= 1
                l += 1
        return m
        