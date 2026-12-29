class Solution(object):
    def maxProfit(self, n, edges, score):
        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        N = 1 << n
        dp = [-1] * N
        dp[0] = 0

        for mask in range(N):
            if dp[mask] == -1:
                continue

            pos = bin(mask).count('1') + 1

            for i in range(n):
                if not (mask & (1 << i)) and (pre[i] & mask) == pre[i]:
                    nxt = mask | (1 << i)
                    val = dp[mask] + score[i] * pos
                    if val > dp[nxt]:
                        dp[nxt] = val

        return dp[N - 1]