"""
LeetCode 500: Keyboard Row
Problem: Find words that can be typed using letters of a single keyboard row.
Approach: Create sets for all three keyboard rows. Convert each word into a lowercase set.
Check if all characters belong to any one row. Append matching words to the result.
Time: O(n * k)
Space: O(1) auxiliary space
"""
class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        set1 = {'q','w','e','r','t','y','u','i','o','p'}
        set2 = {'a','s','d','f','g','h','j','k','l'}
        set3 = {'z','x','c','v','b','n','m'}
        result = []
        for i in words:
            wordset = set(i.lower())
            if (wordset&set1 == wordset) or (wordset&set2 == wordset) or (wordset&set3 == wordset):
                result.append(i)
        return result
