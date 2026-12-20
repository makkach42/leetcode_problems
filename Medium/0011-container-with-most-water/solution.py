class Solution:
    def maxArea(self, height: list[int]) -> int:
        i = 0
        j = len(height) - 1
        max_val = 0

        while i != j:
            area = (j - i) * min(height[i], height[j])
            if area > max_val:
                max_val = area
            if height[i] < height[j]:
                i += 1
            else:
                j -= 1
        return max_val
        
