class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        joined = []
        if len(word1) >= len(word2):
            for i in range(len(word2)):
                joined.append(word1[i])
                joined.append(word2[i])
            if len(word1) != len(word2):
                joined.append(word1[len(word2):])
        else:
            for i in range(len(word1)):
                    joined.append(word1[i])
                    joined.append(word2[i])
            if len(word1) != len(word2):
                joined.append(word2[len(word1):])

        return "".join(joined)

        
