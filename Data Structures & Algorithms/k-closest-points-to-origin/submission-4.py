class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def pivot(nums, l, r):
            p = (l + r) // 2
            piv = nums[p]
            nums[p], nums[l] = nums[l], nums[p]
            i, j = l + 1, r
            while i <= j:
                if nums[i] <= piv:
                    i += 1
                else:
                    nums[i],nums[j] = nums[j], nums[i]
                    j -= 1
            nums[j], nums[l] = nums[l], nums[j]
            return j
        def quickselect(nums, l, r, target):
            p = pivot(nums, l, r)
            if p == target:
                return [(x,y) for _,x,y in nums[:p+1]]
            if p > target:
                return quickselect(nums, l, p-1, target)
            else:
                return quickselect(nums, p+1, r, target)
        p = [(x**2 + y**2, x, y) for x,y in points]
        return quickselect(p, 0, len(p) - 1, k - 1)