class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        answer = []
        for i, num in enumerate(nums):
            if i == 0:
                answer.append(num)
                continue
            pos = len(answer) - 1
            if num < answer[pos] and num > answer[0]:
                answer.pop()
                answer.append(num)
                continue
            elif num < answer[0]:
                answer[0] = num
                continue
            elif num > answer[pos]:
                answer.append(num)
                continue

        if len(answer) >= 3:
            return True
        return False
