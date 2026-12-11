class Solution(object):
    def searchRange(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """

        left = 0
        right = len(nums) - 1
        mid = (left + right) // 2

        first = -1
        last = -1

        while left <=right:
            mid = (left + right) // 2

            if nums[mid] == target:
                first = mid
                right = mid - 1
            
            elif nums[mid] > target:
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
        
        left = 0
        right = len(nums) - 1
        mid = (left + right) // 2

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                last = mid
                left = mid + 1
            
            elif nums[mid] > target:
                right = mid - 1
            else:
                left = mid + 1
        # if first !=-1:
            
        return [first, last]

        



        
            

        