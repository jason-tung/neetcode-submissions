class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3):
            return False
        dp = {}
        def sol(i, j):
            if i == len(s1) and j == len(s2):
                return True
            if (i, j) not in dp:
                if i == len(s1):
                    dp[(i,j)] = s2[j] == s3[i+j] and sol(i, j + 1)
                elif j == len(s2):
                    dp[(i,j)] = s1[i] == s3[i+j] and sol(i + 1, j)
                else:
                    dp[(i,j)] = s2[j] == s3[i+j] and sol(i, j + 1) or  s1[i] == s3[i+j] and sol(i + 1, j)
            return dp[(i, j)]
        return sol(0,0)