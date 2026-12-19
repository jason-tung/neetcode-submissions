class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        def partition(l, r):
            piv = nums[r]
            i, j = 0, r
            while i < j:
                if nums[i] < piv:
                    j -= 1
                    nums[i], nums[j] = nums[j], nums[i]
                else:
                    i += 1
            nums[j], nums[r] = nums[r], nums[j]
            return j 
        def qs(l,r):
            p = partition(l, r)
            if p == k - 1:
                return nums[p]
            if p > k - 1:
                return qs(l, p - 1)
            return qs(p + 1, r)
        return qs(0, len(nums) - 1)