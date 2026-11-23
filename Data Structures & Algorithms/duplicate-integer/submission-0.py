class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        NoDuplicateSet = set(nums)

        if len(NoDuplicateSet) != len(nums):
            return True
        else:
            return False