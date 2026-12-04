class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        co = 1
        for i in range(len(digits) - 1, -1, -1):
            raw = co + digits[i]
            co = raw // 10
            digits[i] = raw % 10
            if not co:
                return digits
        return [1] + digits