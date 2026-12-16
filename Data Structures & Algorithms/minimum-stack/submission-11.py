class MinStack:

    def __init__(self):
        self.diffs = []
        self.min = 0

    def push(self, val: int) -> None:
        if not self.diffs:
            self.diffs.append(0)
            self.min = val
        else:
            diff = val - self.min
            if diff < 0:
                self.min = val
            self.diffs.append(diff)

    def pop(self) -> None:
        top = self.diffs.pop()
        if top < 0:
            self.min = self.min - top


    def top(self) -> int:
        top = self.diffs[-1]
        if top < 0:
            return self.min
        return self.min + top

    def getMin(self) -> int:
        return self.min
