class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        alt_product = 1
        for num in nums:
            product *= num
            if num != 0:
                alt_product *= num
        
        res = []
        for i in range(len(nums)):
            if nums[i] == 0 :
                res.append(int(alt_product))
            else :
                value = int(product/nums[i])
                res.append(value)
        
        return res

# passed only 3/51 test cases.
