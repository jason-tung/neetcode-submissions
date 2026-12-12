d = {'(': ')', '{': '}', '[': ']'}
class Solution:
    def isValid(self, s: str) -> bool:
        res = []
        for c in s:
            if c in d:
                res.append(c)
            elif not res or d[res.pop()] != c:
                return False
        return not res