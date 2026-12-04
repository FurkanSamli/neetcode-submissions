class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sorted_nums = sorted(set(nums))
        if (len(nums)==0):
            return 0
            
        longest_sq = 1
        sq = 1

        for i,n in enumerate(sorted_nums[:len(sorted_nums)-1]):
            if sorted_nums[i+1] == n+1:
                sq += 1
                longest_sq = max(sq,longest_sq)
            else:
                sq = 1
        return longest_sq
        