class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 1:
            return len(s)
        l = 0
        r = 1
        m = 1 if s[l] == s[r] else 2
        u = {s[0], s[1]}

        while r < len(s) - 1:
            if s[r + 1] not in u:
                r += 1
                u.add(s[r])
            else:
                while s[r + 1] in u:
                    u.discard(s[l])
                    l += 1
                r += 1
                u.add(s[r])              
            m = max(len(u), m)
        return m