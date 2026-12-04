class Solution:
    def checkValidString(self, s: str) -> bool:
        opened = []
        stars = []
        for i, c in enumerate(s):
            if c == "(":
                opened.append(i)
            elif c == ")":
                if opened:
                    opened.pop()
                elif stars:
                    stars.pop()
                else:
                    return False
            else:
                stars.append(i)
        while opened:
            right_most_star = stars.pop() if stars else -1
            if right_most_star < opened.pop():
                return False
        return True