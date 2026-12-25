class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        set1 = set()
        set2 = set()
        for i in nums1:
            set1.add(i)
        for i in nums2:
            set2.add(i)
        
        an1 = []
        tmp = set(nums1)
        nums1 = list(tmp)
        for i in nums1:
            if i in set2:
                continue
            an1.append(i)
        
        an2 = []
        tmp = set(nums2)
        nums2 = list(tmp)
        for i in nums2:
            if i in set1:
                continue
            an2.append(i)
        
        answer = [an1, an2]
        return answer
