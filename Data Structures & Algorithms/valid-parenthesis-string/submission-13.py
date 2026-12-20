class Solution:
    def checkValidString(self, s: str) -> bool:
        open_stack, wild_stack = [], []
        for i,c in enumerate(s):
            if c == "(":
                open_stack.append(i)
            elif c == ")":
                if not open_stack:
                    if not wild_stack:
                        return False
                    wild_stack.pop()
                else:
                    open_stack.pop()
            else:
                wild_stack.append(i)
        while open_stack:
            top = open_stack.pop()
            if not wild_stack or wild_stack.pop() < top:
                return False
        return True