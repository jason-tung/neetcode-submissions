class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = r = most_freq = m = 0
        d = Counter()
        while r < len(s):
            d[s[r]] += 1
            if d[s[r]] > most_freq:
                most_freq = d[s[r]]
            if r - l + 1 > most_freq + k:
                d[s[l]] -= 1
                l += 1
            m = max(m, r - l + 1)
            r += 1
        return m
                