class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # create a copy and sort the copy
        A = []
        for i,num in enumerate(nums):
            A.append([num, i])
        A.sort()

        # initiate i at start and j at last.
        i,j = 0, len(nums) -1
        
        while(i<j):
            # add values of i's indexes' value and j's indexes' value
            curr = A[i][0] + A[j][0] # 0th is value, at 1st is index
            if curr == target:
                return [min(A[i][1], A[j][1]), 
                        max(A[i][1], A[j][1])]
            elif curr < target:
                i += 1
            else:
                j -= 1
        return []

