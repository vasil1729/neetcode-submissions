class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        if len(cost) == 1:
            return cost[0]
        if len(cost) == 2:
            return min(cost)

        min_cost = cost[:2]

        for i in range(2, len(cost)):
            # Calculate the minimum cost to reach the current step
            current_cost = cost[i] + min(min_cost[i - 1], min_cost[i - 2])
            min_cost.append(current_cost)

        # Return the minimum cost to reach the top of the stairs
        return min(min_cost[-1], min_cost[-2])