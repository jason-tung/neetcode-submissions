class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        buffer = defaultdict(int)
        majority_count = l = m = 0
        for r, c in enumerate(s):
            buffer[c] += 1
            if buffer[c] > majority_count:
                majority_count = buffer[c]
            if r - l + 1 > majority_count + k:
                buffer[s[l]] -= 1
                l += 1
            m = max(m, r - l + 1)
        return m
                