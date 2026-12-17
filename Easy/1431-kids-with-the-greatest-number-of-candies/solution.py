class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        pos = []
        for i in range(len(candies)):
            if candies[i] + extraCandies >= max(candies):
                pos.append(True)
            else:
                pos.append(False)
        
        return pos

        
