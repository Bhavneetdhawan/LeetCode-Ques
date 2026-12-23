class Solution(object):
    def appealSum(self, s):
        last = {}
        total = 0
        curr = 0

        for i in range(len(s)):
            ch = s[i]

            curr += i - last.get(ch, -1)
            total += curr

            last[ch] = i

        return total
        