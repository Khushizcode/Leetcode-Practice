"""
LeetCode 506: Relative Ranks
Problem: Assign medals or numerical ranks based on athletes' scores.
Approach: Sort scores in descending order to determine their ranks. Store each score and its corresponding rank in a dictionary.
Generate the result in the original score order.
Time: O(n log n)
Space: O(n)
"""
class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        sorted_score = sorted(score, reverse=True)
        medals = ["Gold Medal", "Silver Medal", "Bronze Medal"]
        rank_mapping = {
            s: medals[i] if i < 3 else str(i + 1)
            for i, s in enumerate(sorted_score)
        }
        return [rank_mapping[s] for s in score]
