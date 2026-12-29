class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        '''
        can buy on day i and sell on day i+1
        don't need to track actual transactions
        buying 1 holding through 3,5 and selling at 6 gives same profit
        capture every upward price movement so ie this is greedy
        '''
        profit = 0
        for i in range(1, len(prices)):
            #have to compare with next index not first
            #0-1 = -1, not a valid index
            if prices[i] > prices[i-1]:
                profit += (prices[i] - prices[i-1])
        return profit

        