class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        result = set()
        res = []

        number = 0
        start = 0
        def dfs(number, start):
            if number == target:
                key = tuple(sorted(res.copy()))
                result.add(key)
                #print(result)
                return
            if number > target:
                return

            for i in range(start, len(nums)):
                res.append(nums[i])
                dfs(number + nums[i], i)
                res.pop()

            return
        
        dfs(number, start)

        return list(result)