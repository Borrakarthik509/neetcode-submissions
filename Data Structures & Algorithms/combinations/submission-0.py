class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        result=[]
        def backtrack(path,i):
            if len(path)==k:
                result.append(path.copy())
                return
            elif len(path)>k:
                return
            if i>n:
                return
            path.append(i)
            backtrack(path,i+1)
            path.pop()
            backtrack(path,i+1)
        backtrack([],1)
        return result