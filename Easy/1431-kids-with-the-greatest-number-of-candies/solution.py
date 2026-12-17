class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        sort = sorted(candies)
        pos = []
        for i in range(len(sort)):
            if sort[i] + extraCandies >= max(sort):
                pos.append(i)
                break
            
        kids = sort[pos[0]:]
        pos = []
        for i in range(len(candies)):
            if candies[i] in kids:
                pos.append(True)
            else:
                pos.append(False)
        
        return pos

        
