class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        i = 0
        j = i + k
        max_avg = -math.inf
        base = sum(nums[i:j])

        while j <= len(nums):
            base2 = base - nums[i]
            if j < len(nums):
                base2 = base2 + nums[j]
            avg = base / k
            if avg > max_avg:
                max_avg = avg
            i += 1
            j += 1
            base = base2

        return max_avg
