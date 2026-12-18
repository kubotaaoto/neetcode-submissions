class Solution:

    def encode(self, strs: List[str]) -> str:
        newStr = ""
        for s in strs:
            newStr += str(len(s)) + "#" + s
        return newStr

    def decode(self, s: str) -> List[str]:
        a, b = 0, 0
        res = []
        while a < len(s):
            while s[b] != "#":
                b += 1
            length = int(s[a:b])
            a = b + 1
            b = b + length + 1
            res.append(s[a:b])
            a = b
        return res