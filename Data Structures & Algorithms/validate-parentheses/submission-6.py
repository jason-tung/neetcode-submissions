d = {'(': ')', '{': '}', '[': ']'}
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if c in d:
                stack.append(d[c])
            elif not stack or stack.pop() != c:
                return False
        return not stack