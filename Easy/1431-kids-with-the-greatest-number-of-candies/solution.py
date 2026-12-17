class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        pos = []
        max_candies = max(candies)
        for i in candies:
            if i + extraCandies >= max_candies:
                pos.append(True)
            else:
                pos.append(False)
        
        return pos

        
