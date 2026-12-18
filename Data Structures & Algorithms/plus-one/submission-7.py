class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        carry = 1
        i = len(digits) - 1
        while carry:
            if i == -1:
                digits.insert(0, carry)
                break
            subtotal = digits[i] + carry
            digits[i] = subtotal % 10
            carry = subtotal // 10
            i -= 1
        return digits