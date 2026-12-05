class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        i = 1
        while i * i < num:
            i += 1
        return True if i * i == num else False


if __name__ == "__main__":
    s = Solution()
    print(s.isPerfectSquare(16) == True)
    print(s.isPerfectSquare(23) == False)
    print(s.isPerfectSquare(9) == True)
    print(s.isPerfectSquare(4) == True)
    print(s.isPerfectSquare(6) == False)