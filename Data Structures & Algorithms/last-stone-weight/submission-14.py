class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heaviest = max(stones)
        weight_freqs = [0] * (heaviest + 1)
        for k in stones:
            weight_freqs[k] += 1
        w = heaviest
        held = 0
        while w > 0:
            if not weight_freqs[w] or not held and weight_freqs[w] % 2 == 0:
                w -= 1
                continue
            if not held:
                held = w
                w -= 1
            else:
                weight_freqs[w] -= 1
                diff = held - w
                if diff > w:
                    held = diff
                else:
                    weight_freqs[diff] += 1
                    held = 0
        return held