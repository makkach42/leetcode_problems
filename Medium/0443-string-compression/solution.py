class Solution:
    def compress(self, chars: list[str]) -> int:
        i = 0
        j = 0
        og_len = len(chars)
        while i < len(chars):
            while chars[j] == chars[i]:
                if j == len(chars) - 1:
                    j += 1
                    break
                j += 1
            length = j - i
            if length != 1:
                k = 0
                while (k < length - 1):
                    chars.pop(i)
                    k += 1
                if length < 10:
                    chars.insert(i + 1, str(f"{length}"))
                else:
                    characters = list(str(f"{length}"))
                    for char in reversed(characters):
                        chars.insert(i + 1, char)
            i += 1 if length == 1 else 1 + len(str(length))
            j = i
        return len(chars)
