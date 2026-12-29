class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        i = 0
        while i < len(nums):
            product = 1
            for j in range(len(nums)):
                if j == i :
                    continue
                else:
                    product *= nums[j]
            res.append(product)
            i += 1
        return res