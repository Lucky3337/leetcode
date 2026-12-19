from math import isqrt


class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        if num <= 1:
            return False

        total = 1

        for i in range(2, isqrt(num) + 1):
            if num % i == 0:
                total += i
                if i * i != num:
                    total += num // i

        return total == num



if __name__ == "__main__":
    s = Solution()
    print(s.checkPerfectNumber(28) == True)
    print(s.checkPerfectNumber(7) == False)