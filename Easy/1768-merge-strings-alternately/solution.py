class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        word = []
        len1 = len(word1)
        len2 = len(word2)
        
        remainder = 0

        if len1 < len2:
            length = len1
            remainder = len2 - len1
        else:
            length = len2
            remainder = len1 - len2
        
        for i in range(length):
            word.append(word1[i])
            word.append(word2[i])

        if len1 < len2:
            for i in range(remainder):
                word.append(word2[len2 - remainder + i])
        else:
            for i in range(remainder):
                word.append(word1[len1 - remainder + i])

        return "".join(word)
