class Solution(object):
    def findFarmland(self, land):
        """
        :type land: List[List[int]]
        :rtype: List[List[int]]
        """
        m = len(land)
        n = len(land[0])
        ans = []

        def dfs(r, c):
            if r >= m or c >= n or land[r][c] == 0:
                return

            land[r][c] = 0

            dfs(r + 1, c)
            dfs(r, c + 1)

        for i in range(m):
            for j in range(n):
                if land[i][j] == 1:
                    r1, c1 = i, j

                    r2, c2 = i, j

                    while r2 + 1 < m and land[r2 + 1][j] == 1:
                        r2 += 1

                    while c2 + 1 < n and land[i][c2 + 1] == 1:
                        c2 += 1

                    ans.append([r1, c1, r2, c2])

                    for x in range(r1, r2 + 1):
                        for y in range(c1, c2 + 1):
                            land[x][y] = 0

        return ans