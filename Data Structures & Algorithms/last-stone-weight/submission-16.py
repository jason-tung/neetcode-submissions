class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heaviest = max(stones)
        freqs = [0] * (heaviest + 1)
        for s in stones:
            freqs[s] += 1
        held = 0
        w = heaviest
        while w:
            if not freqs[w] or not held and freqs[w] % 2 == 0:
                w -= 1
                continue
            elif not held:
                held = w
                w -= 1
            else:
                diff = held - w
                freqs[w] -= 1
                if diff >= w:
                    held = diff
                else:
                    held = 0
                    freqs[diff] += 1
        return held