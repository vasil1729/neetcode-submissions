class Solution:
    def climbStairs(self, n: int) -> int:
        # Initialize the array with the base cases
        dp = [1, 2]

        # Fill the array using dynamic programming
        for i in range(2, n):
            dp.append(dp[i - 1] + dp[i - 2])

        # Return the number of ways to climb n steps
        return dp[n - 1]