class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        set_nums = set(nums)
        sorted_nums = sorted(set_nums)

        longest = 0
        longest_list = [sorted_nums[0]]

        for i in range(1, len(sorted_nums)):
            if sorted_nums[i] == sorted_nums[i - 1] + 1:
                longest_list.append(sorted_nums[i])
            else:
                longest = max(longest, len(longest_list))
                longest_list = [sorted_nums[i]]

        longest = max(longest, len(longest_list))

        return longest
