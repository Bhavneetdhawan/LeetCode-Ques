class Solution(object):
    def secondHighest(self, s):
        d = sorted(set(c for c in s if c.isdigit()))
        return int(d[-2]) if len(d) > 1 else -1