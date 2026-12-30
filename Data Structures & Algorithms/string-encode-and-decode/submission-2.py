class Solution:

    def encode(self, strs: List[str]) -> str:
        out = ""
        for i in strs:
            out += str(len(i))
            out += "#"
            out += i
        print(out)
        return out

    def decode(self, s: str) -> List[str]:
        out = []
        n = ""
        ind = 0
        while ind < len(s):
            c = s[ind]
            if c != "#":
                n += c
            if c == "#":
                print("n", n)
                l = ind + int(n)
                out.append(s[ind+1:l+1])
                print(out[-1])
                ind += int(n)
                n = ""
            ind += 1
        return out