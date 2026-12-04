class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        while n > 1:
            n /= 4
        return True if n == 1 else False


if __name__ == "__main__":
    s = Solution()
    print(s.isPowerOfFour(16) == True)
    print(s.isPowerOfFour(-111) == False)
    print(s.isPowerOfFour(64) == True)
