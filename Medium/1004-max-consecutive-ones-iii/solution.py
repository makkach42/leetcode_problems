class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        i = 0
        j = 0
        counter = 0
        length = len(nums)
        max_size = 0
        while j < length:
            if counter > k:
                if nums[i] == 0:
                    counter -= 1
                i += 1
                continue
            if nums[j] == 0:
                counter += 1
            if counter <= k:
                if max_size < j - i + 1:
                    max_size = j - i + 1
            j += 1
        return max_size
                

            
