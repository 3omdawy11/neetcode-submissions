class Solution:
    def climbStairs(self, n: int) -> int:

        arr = [-1] * (n + 1)

        def dp(step):

            if step == 0 or step == 1:
                return 1

            if arr[step] != -1:
                return arr[step]
            
            arr[step] = dp(step - 1) + dp(step - 2)

            return arr[step]
        
        return dp(n)