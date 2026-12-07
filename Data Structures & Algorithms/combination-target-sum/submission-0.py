class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result=[]
        def backtrack(current,index):
            if index==len(nums):
                return
            if sum(current)>target:
                return
            elif sum(current)==target:
                result.append(current.copy())
                return
            current.append(nums[index])
            backtrack(current,index)
            current.pop()
            backtrack(current,index+1)
        backtrack([],0)
        return result

