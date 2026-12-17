class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = ['a', 'i', 'u', 'e', 'o']
        vowels_upper = ['A', 'I', 'U', 'E', 'O']
        positions = []
        for i, letter in enumerate(s):
            if letter in vowels or letter in vowels_upper:
                positions.append(i)
        
        length = len(positions)

        data = list(s)

        while positions:
            if (positions[0] == positions[-1]):
                positions.pop()
                break
            tmp = data[positions[0]]
            data[positions[0]] = data[positions[-1]]
            data[positions[-1]] = tmp
            positions.pop(0)
            positions.pop()
                
        return "".join(data)

        
