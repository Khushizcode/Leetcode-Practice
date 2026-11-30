"""
LeetCode 121: Best Time to Buy and Sell Stock
Problem: You are given an array prices where prices[i] is the price of a given stock on the ith day.
You want to maximize your profit by choosing a single day to buy one stock and choosing a different day in the future to sell that stock.
Approach: Track the minimum price seen so far and calculate
the best profit for each possible selling day.
Time: O(n)
Space: O(1)
"""
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        left = 0
        right = 1
        profit = 0
        while right < len(prices):
            if prices[left] < prices[right]:
                profit = max(prices[right] - prices[left], profit)
            else:
                left = right
            right += 1
        return profit
