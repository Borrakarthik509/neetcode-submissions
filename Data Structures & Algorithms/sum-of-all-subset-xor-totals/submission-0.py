class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        result=[]
        def backtrac(current,index):
            if index==len(nums):
                if len(current)<1:
                    return
                elif len(current)==1:
                    result.append(current[0])
                    return
                else:
                    ans=current[0]
                    for i in range(1,len(current)):
                        ans^=current[i]
                    result.append(ans)
                    return
            current.append(nums[index])
            backtrac(current,index+1)
            current.pop()
            backtrac(current,index+1)
        if len(nums)>0:
            backtrac([],0)
            a=result[0]
            if len(result)>1:
                for i in range(1,len(result)):
                    a+=result[i]
            return a
        return 0
        

