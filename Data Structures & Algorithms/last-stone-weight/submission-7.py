class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        freqs = [0] * (max(stones) + 1)
        for s in stones:
            freqs[s] += 1
        w = len(freqs) - 1
        s1 = s2 = 0
        while True:
            if s1 and s2:
                diff = s1 - s2 
                if diff > w: 
                    s1 = diff 
                else:
                    s1 = 0
                    freqs[diff] += 1
                s2 = 0
            if w <= 0:
                return s1
            if not freqs[w]:
                w -= 1
                continue
            if not s1:
                if freqs[w] % 2 == 0:
                    w -= 1
                    continue
                s1 = w
                freqs[w] -= 1
            elif not s2:
                s2 = w
                freqs[w] -= 1
                