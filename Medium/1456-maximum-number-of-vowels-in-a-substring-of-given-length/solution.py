class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        i = 0
        j = i + k
        max_vowels = 0
        sub = s[0:k]
        counter = 0
        length = len(s)
        for k in sub:
            if k == 'a' or k == 'i' or k == 'u' or k == 'e' or k == 'o':
                counter += 1
        max_vowels = counter
        while j <= length:
            if s[i] == 'a' or s[i] == 'i' or s[i] == 'u' or s[i] == 'e' or s[i] == 'o':
                counter -= 1
            if (j < length) and (s[j] == 'a' or s[j] == 'i' or s[j] == 'u' or s[j] == 'e' or s[j] == 'o'):
                counter += 1
            i += 1
            j += 1
            if counter > max_vowels:
                max_vowels = counter
        
        return max_vowels

            

            
