class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left_p_list = [1]
        right_p_list = [1]
        res = []
        left_p = 1
        right_p = 1

        for i in range(len(nums)-1):
            left_p *= nums[i]
            left_p_list.append(left_p)

            right_p *= nums[len(nums)-1-i]
            right_p_list.append(right_p)

        for i in range(len(nums)-1,0,-1):
            right_p *= nums[i]
            right_p_list.append(right_p)
        
        for i in range(len(nums)):
            res.append(left_p_list[i] * right_p_list[len(nums)-1-i])
        
        return res

    






