class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        positions = []
        tmp = list(t)[::-1]
        for i in reversed(s):
            try:
                positions.append(len(tmp) - 1 - tmp.index(i))
                tmp.pop(tmp.index(i))
            except ValueError:
                return False

        tmp2 = []
        for i in reversed(positions):
            tmp2.append(t[i])
        
        tmp3 = "".join(tmp2)
        if tmp3 == s:
            return True
        return False
