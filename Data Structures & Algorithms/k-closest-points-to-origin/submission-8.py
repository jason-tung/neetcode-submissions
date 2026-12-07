class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        edges = [(x**2+y**2, x, y) for x,y in points]
        def partition(nums, l, r):
            piv = nums[r]
            j = l
            for i in range(l,r):
                if nums[i] < piv:
                    nums[i], nums[j] = nums[j], nums[i]
                    j += 1
            nums[j], nums[r] = nums[r], nums[j]
            return j
        def qs(nums, l, r, k):
            p = partition(nums, l, r)
            if k == p:
                return [(x,y) for _,x,y in nums[:k+1]]
            if p > k:
                r = p - 1
            else:
                l = p + 1
            return qs(nums, l, r, k)
        return qs(edges, 0, len(edges) - 1, k - 1)