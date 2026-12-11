class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        n = len(s)
        m = len(t)

        if n > m:
            return False

        left = [None] * (n + 1)
        right = [None] * (n + 1)

        left[0] = -1
        j = 0

        for i in range(n):
            if left[i] is None:
                break

            while j < m and s[i] != t[j]:
                j += 1

            if j < m:
                left[i + 1] = j
                j += 1

        if left[n] is not None:
            return True

        right[n] = m
        j = m - 1

        for i in range(n - 1, -1, -1):
            if right[i + 1] is None:
                break

            while j >= 0 and s[i] != t[j]:
                j -= 1

            if j >= 0:
                right[i] = j
                j -= 1

        for i in range(n):
            if (left[i] is not None and
                right[i + 1] is not None and
                left[i] + 1 < right[i + 1]):
                return True

        return False