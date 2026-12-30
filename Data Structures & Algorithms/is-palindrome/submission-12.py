class Solution:
    def isPalindrome(self, s: str) -> bool:
        ns = ""

        for i in s:
            if i.isalpha() or i.isdigit():
                ns += i.lower()
        print(ns)

        l = 0
        r = len(ns) - 1

        while l < r:
            if (ns[l] != ns[r]):
                return False
            l += 1
            r -= 1
        return True