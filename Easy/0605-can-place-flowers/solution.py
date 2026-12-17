class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        flag = 0
        length = len(flowerbed)
        for i in range(length):
            current = flowerbed[i]
            if flag:
                flag = 0
                continue
            if current == 1:
                flag = 1
                continue
            else:
                if (current == 0 and ((i + 1 < length and flowerbed[i + 1] == 0) or (i == length - 1))):
                    current = 1
                    flag = 1
                    n -= 1
                    continue

        if n <= 0:
            return True
        return False

        
