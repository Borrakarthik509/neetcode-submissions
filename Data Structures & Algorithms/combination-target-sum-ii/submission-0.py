class Solution:
    def combinationSum2(self, nums: List[int], target: int) -> List[List[int]]:

        result = []
        nums.sort()

        def backtrack(current,index,k):

            if k == 0:
                result.append(current.copy())
                return
            elif k < 0:
                return
            if index == len(nums):
                return

            current.append(nums[index])
            backtrack(current,index+1,target-sum(current))
            current.pop()
            while index+1 < len(nums) and nums[index] == nums[index+1]:
                index+=1
            backtrack(current,index+1,target-sum(current))
            
            
        backtrack([],0,target)   
        return result

