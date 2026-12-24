class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        prefixed = []
        prefixed.append(0)
        for i, num in enumerate(gain):
            prefixed.append(prefixed[i] + gain[i])
        
        return max(prefixed)
