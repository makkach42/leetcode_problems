class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        counter = {}
        for i in arr:
            if i in counter:
                counter[i] += 1
            else:
                counter[i] = 1
        
        counts = []

        
        for i in counter.values():
            if i in counts:
                return False
            counts.append(i)

        
        return True
