class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        result = ""

        for word in words:
            result += word

            if result == s:
                return True

            if len(result) >= len(s):
                return False

        return False