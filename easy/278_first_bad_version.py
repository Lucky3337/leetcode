# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left = 1
        right = n
        while left < right:
            mid = (left + right) // 2
            if isBadVersion(mid):
                # If it is the bad version discard all elements from right and move right border
                right = mid
            else:
                # If it is the bad version discard all elements from left and move left border
                left = mid + 1
        return right