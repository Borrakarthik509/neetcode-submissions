class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []
        def backtrac(current,index):
            if index==len(nums):
                result.append(current.copy())
                return
            current.append(nums[index])
            backtrac(current,index+1)
            current.pop()
            while index + 1 < len(nums) and nums[index] == nums[index + 1]:
                index += 1
            backtrac(current,index+1)
        backtrac([],0)
        return result
                