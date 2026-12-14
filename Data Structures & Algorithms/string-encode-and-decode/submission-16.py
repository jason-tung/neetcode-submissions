class Solution:

    def encode(self, strs: List[str]) -> str:
        return ''.join(f'{len(s)}@{s}' for s in strs)

    def decode(self, s: str) -> List[str]:
        res = []
        l = 0
        while l < len(s):
            r = s.index("@", l)
            strlen = int(s[l:r])
            res.append(s[r+1:r+1+strlen])
            l = r+1+strlen
        return res