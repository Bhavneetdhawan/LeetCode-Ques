class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        if len(freq) <= k:
            return 0

        values = sorted(freq.values(), reverse=True)

        ans = 0
        for i in range(k, len(values)):
            ans += values[i]

        return ans
