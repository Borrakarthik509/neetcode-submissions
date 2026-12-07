class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        def backtrac(current,index):
            if index==len(nums):
                result.append(current.copy())
                return
            current.append(nums[index])
            backtrac(current,index+1)
            current.pop()
            backtrac(current,index+1)
        backtrac([],0)
        return result
                