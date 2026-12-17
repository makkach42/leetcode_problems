class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        first = str1 + str2
        second = str2 + str1
        if first != second:
            return ""
        gcd = math.gcd(len(str1), len(str2))
        pattern = str1[:gcd]
        return pattern
        
