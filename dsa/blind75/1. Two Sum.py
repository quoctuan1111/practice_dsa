class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        dic = {}
        for i in range(len(nums)):
            num = nums[i]
            comp = target - num
            if comp in dic:
                return[i, dic[comp]]
            dic[num] = i
        return[-1, -1]