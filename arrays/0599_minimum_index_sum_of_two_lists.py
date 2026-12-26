"""
LeetCode 599: Minimum Index Sum of Two Lists
Problem: Find common strings with the minimum sum of their indices in two lists.
Approach: Store elements of list1 with their indices in a hash map. Traverse list2 and calculate index sums for common strings.
Update the result for smaller sums and append for equal sums.
Time: O(n + m)
Space: O(n)
"""
class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
        index_map = {name: i for i, name in enumerate(list1)}
        result = []
        min_ind_sum = float('inf')
        for i, name in enumerate(list2):
            if name in index_map:
                list1_index = index_map[name]
                list2_index = i
                index_sum = list1_index + list2_index
                if index_sum < min_ind_sum:
                    min_ind_sum = index_sum
                    result = [name]
                elif index_sum == min_ind_sum:
                    result.append(name)
        return result


