class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        dists = []
        n = len(points)
        for i in range(n):
            x1,y1 = points[i]
            dists.append((x1**2 + y1**2, i))
        def partition(l,r):
            piv = dists[r]
            i = l
            for j in range(l, r):
                if dists[j] < piv:
                    dists[j], dists[i] = dists[i], dists[j]
                    i += 1
            dists[i], dists[r] = dists[r], dists[i]
            return i
        def qs(l,r):
            p = partition(l,r)
            if p == k - 1:
                return [points[i] for _,i in dists[:k]]
            if p > k - 1:
                return qs(l, p - 1)
            return qs(p + 1, r)
        return qs(0, len(dists) - 1)

    