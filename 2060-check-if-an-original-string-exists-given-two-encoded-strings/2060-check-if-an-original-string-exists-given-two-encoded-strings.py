class Solution(object):
    def possiblyEquals(self, s1, s2):
        dp = set()
        stack = [(0, 0, 0)]

        while stack:
            i, j, diff = stack.pop()

            if (i, j, diff) in dp:
                continue

            dp.add((i, j, diff))

            if i == len(s1) and j == len(s2):
                if diff == 0:
                    return True
                continue

            if i < len(s1) and s1[i].isdigit():
                num = 0
                k = i
                while k < len(s1) and s1[k].isdigit():
                    num = num * 10 + int(s1[k])
                    k += 1
                    stack.append((k, j, diff + num))

            if j < len(s2) and s2[j].isdigit():
                num = 0
                k = j
                while k < len(s2) and s2[k].isdigit():
                    num = num * 10 + int(s2[k])
                    k += 1
                    stack.append((i, k, diff - num))

            if diff > 0 and j < len(s2) and s2[j].isalpha():
                stack.append((i, j + 1, diff - 1))

            if diff < 0 and i < len(s1) and s1[i].isalpha():
                stack.append((i + 1, j, diff + 1))

            if diff == 0 and i < len(s1) and j < len(s2):
                if s1[i] == s2[j] and s1[i].isalpha():
                    stack.append((i + 1, j + 1, 0))

        return False