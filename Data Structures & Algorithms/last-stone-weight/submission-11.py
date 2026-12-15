class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        freqs = [0] * (max(stones) + 1)
        for s in stones:
            freqs[s] += 1
        w = len(freqs) - 1
        held = 0
        while w > 0:
            if not freqs[w]:
                w -= 1
            elif not held:
                if freqs[w] % 2:
                    held = w
                freqs[w] = 0
            else:
                diff = held - w
                freqs[w] -= 1
                if diff > w:
                    held = diff 
                else:
                    freqs[diff] += 1
                    held = 0
        return held
            
            
    