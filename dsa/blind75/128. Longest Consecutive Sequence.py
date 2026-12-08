class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        num_set = set(nums)
        longest = 0
        for nums in num_set:
            if nums - 1 not in num_set:
                count = 0
                curr = nums
                while curr in num_set:
                    count += 1
                    curr += 1
                longest = max(longest, count)
        return longest