class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n > 0:
            while n >= 1:
                if n == 1:
                    return True
                n /= 3
        return False


if __name__ == "__main__":
    ...
    # s =  Solution()
    # print(s.isPowerOfThree(-3) == False)
    # print(s.isPowerOfThree(1) == True)
    # print(s.isPowerOfThree(-1) == False)
    # print(s.isPowerOfThree(100) == False)
    # print(s.isPowerOfThree(27) == True)
    # print(s.isPowerOfThree(81) == True)