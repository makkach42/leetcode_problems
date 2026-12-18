class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        suffix_arr = []
        suffix = 1
        for i in range(len(nums) - 1, -1, -1):
            suffix_arr.insert(0, suffix)
            suffix *= nums[i]
        prefix = 1
        prefix_arr = []
        for i in range(len(nums)):
            prefix_arr.append(prefix)
            prefix *= nums[i]
        answer = []
        for i, num in enumerate(prefix_arr):
            answer.append(num * suffix_arr[i])
        return answer

        
