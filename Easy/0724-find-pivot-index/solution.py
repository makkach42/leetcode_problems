class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        prefixed = []
        suffixed = []

        i = 0
        j = len(nums) - 1

        while i < len(nums):
            if i == 0:
                prefixed.append(0)
                suffixed.append(0)
            else:
                prefixed.append(prefixed[i - 1] + nums[i - 1])
                suffixed.append(suffixed[i - 1] + nums[j + 1])
            i += 1
            j -= 1
        suffixed = suffixed[::-1]
        i = 0
        while i < len(nums):
            if prefixed[i] == suffixed[i]:
                return i
            i += 1

        return -1
