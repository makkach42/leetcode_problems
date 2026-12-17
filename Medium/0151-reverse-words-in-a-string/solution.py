class Solution:
    def reverseWords(self, s: str) -> str:
        s = s.strip()
        words = s.split()
        words = reversed(words)
        words = " ".join(words)
        return words
