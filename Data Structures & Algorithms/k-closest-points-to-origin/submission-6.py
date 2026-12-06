class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def partition(nums,l,r):
            piv = nums[r]
            j = l
            for i in range(l,r):
                if nums[i] <= piv:
                    nums[i], nums[j] = nums[j], nums[i]
                    j += 1
            nums[r], nums[j] = nums[j], nums[r]
            return j
        def qs(nums, l, r, k):
            p = partition(nums, l, r)
            if p == k:
                return [(x,y) for _,x,y in nums[:k+1]]
            if p < k:
                return qs(nums, p + 1, r,k)
            return qs(nums, l, p-1,k)
        return qs([(x**2 + y**2, x, y) for x,y in points], 0, len(points) - 1, k - 1)