class Solution:

    def encode(self, strs: List[str]) -> str:
        r = []
        for s in strs:
            r.append(str(len(s)))
            r.append("@")
            r.append(s)
        return ''.join(r)

    def decode(self, s: str) -> List[str]:
        res = []
        l = 0
        while l < len(s):
            r = l
            while s[r] != "@":
                r += 1
            strlen = int(s[l:r])
            res.append(s[r+1:r+1+strlen])
            l = r+1+strlen
        return res