class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        i = 0
        j = 0
        counter = 0
        max_len = 0
        length = len(nums)
        while j < length:
            if counter > 1:
                if nums[i] == 0:
                    counter -= 1
                i += 1
                continue
            if nums[j] == 0:
                counter += 1
            if counter <= 1:
                if max_len < j - i + 1:
                    max_len = j - i + 1
            j += 1
        return max_len - 1
        
