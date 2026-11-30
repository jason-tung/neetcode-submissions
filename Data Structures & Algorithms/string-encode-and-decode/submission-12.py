class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for k in strs:
            res.append(str(len(k)))
            res.append("@")
            res.append(k)
        return ''.join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        ln = -1
        i = 0
        while i < len(s):
            j = i
            while s[j] != "@":
                j += 1
            ln = int(s[i:j])
            i = j + ln + 1
            res.append(s[j+1:i])
        return res

                
