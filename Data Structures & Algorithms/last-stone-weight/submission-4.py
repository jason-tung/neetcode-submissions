class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        buckets = [0] * (max(stones)+1)
        for s in stones:
            buckets[s] += 1
        w = len(buckets) - 1
        r1 = r2 = None
        while w >= 0:
            if r1 and r2:
                d = r1 - r2 
                if d > w:
                    r1 = d
                else:
                    r1 = None
                    buckets[d] += 1
                r2 = None
            elif buckets[w]:
                if not r1:
                    if buckets[w] % 2 == 0:
                        w -= 1
                        continue
                    r1 = w
                else:
                    r2 = w 
                buckets[w] -= 1
            if not w or buckets[w] == 0:
                w -= 1
        return r1 if r1 else 0
            