class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        m = {'(': ')', '{': '}', '[': ']'}
        for c in s:
            if c in m:
                stack.append(m[c])
            elif not stack or c != stack.pop():
                return False
        return not stack
            