"""
DP
   B1 B2 B3 
A1           0
A2           0
A3           0
A4           0
   0  0  0   0

dp[i][j]

if A[i] == B[j]: 1 + dp[i+1][j+1]
else max(dp[i][j+1],dp[i+1][j])

"""
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        
        # Intialize dp with padding
        dp = [[0]*(len(text2)+1) for _ in range(len(text1)+1)]  

        for i in range(len(text1)-1,-1,-1):
            for j in range(len(text2)-1,-1,-1):
                if text1[i] == text2[j]:
                    dp[i][j] = 1 + dp[i+1][j+1]
                else:
                    dp[i][j] = max(dp[i][j+1],dp[i+1][j])
        
        return dp[0][0]
                





        