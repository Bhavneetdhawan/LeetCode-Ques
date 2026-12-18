class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)

        P = [0] * (n + 1)
        Q = [0] * (n + 1)

        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            Q[i + 1] = Q[i] + cost[i]

        INF = float('inf')
        prev = [INF] * (n + 1)
        prev[0] = 0

        ans = INF

        for t in range(1, n + 1):
            curr = [INF] * (n + 1)
            hull = []
            head = 0

            for i in range(t, n + 1):
                j = i - 1

                if prev[j] != INF:
                    m = -Q[j]
                    b = prev[j]

                    while len(hull) - head >= 2:
                        m1, b1 = hull[-2]
                        m2, b2 = hull[-1]

                        if ((b2 - b1) * (m2 - m) >=
                                (b - b2) * (m1 - m2)):
                            hull.pop()
                        else:
                            break

                    hull.append((m, b))

                x = P[i] + k * t

                while head + 1 < len(hull):
                    m1, b1 = hull[head]
                    m2, b2 = hull[head + 1]

                    if m2 * x + b2 <= m1 * x + b1:
                        head += 1
                    else:
                        break

                if head < len(hull):
                    m, b = hull[head]
                    curr[i] = x * Q[i] + m * x + b

            ans = min(ans, curr[n])
            prev = curr

        return ans
