class Solution:
    def climbStairs(self, n: int) -> int:
        prev2, prev1 = 0, 1
        for _ in range(n):
            prev2, prev1 = prev1, prev2 + prev1
        return prev1
        