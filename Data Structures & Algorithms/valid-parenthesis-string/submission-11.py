class Solution:
    def checkValidString(self, s: str) -> bool:
        minzero=maxzero=0
        for c in s:
            if c == "(":
                minzero += 1
                maxzero += 1
            elif c == ")":
                minzero = max(0, minzero-1)
                maxzero -= 1
                if maxzero<0:
                    return False
            else:
                minzero = max(0, minzero-1)
                maxzero += 1
        return minzero == 0
