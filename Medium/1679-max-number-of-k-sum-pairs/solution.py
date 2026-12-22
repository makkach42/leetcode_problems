class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        i = 0
        nums = sorted(nums)
        j = len(nums) - 1
        counter = 0
        while i < j:
            num = nums[i] + nums[j]
            if num == k:
                counter += 1
                i += 1
                j -= 1
            elif num < k:
                i += 1
            elif num > k:
                j -= 1

        return counter
