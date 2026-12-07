class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        def backtrack(path,val):

            if len(path)==len(nums):
                result.append(path.copy())
                return

            for i in range(len(nums)):

                if val[i]:
                    continue

                path.append(nums[i])
                val[i] = True
                backtrack(path,val)

                path.pop()
                val[i] = False

        backtrack([],[False] * len(nums))
        return result