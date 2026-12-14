"""
LeetCode 495: Teemo Attacking

Problem:
Given an array timeSeries representing the attack times and an integer duration, calculate the total time Ashe remains poisoned. 
Each attack poisons Ashe for the given duration. If another attack occurs before the previous poison ends, the poison duration overlaps.
Approach: Use Single Traversal + Interval Counting.
1. Traverse the attack times.
2. Calculate the time difference between consecutive attacks.
3. If the difference is less than duration, add only the
   difference to the total.
4. Otherwise, add the full duration.
5. Add the duration of the last attack.
6. Return the total poisoned time.
Time: O(n)
Space: O(1)
"""
class Solution:
    def findPoisonedDuration(self, timeSeries: list[int], duration: int) -> int:
        total = 0

        for i in range(1, len(timeSeries)):
            total += min(timeSeries[i] - timeSeries[i - 1], duration)

        return total + duration
