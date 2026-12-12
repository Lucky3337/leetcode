class Solution:
    def arrangeCoins(self, n: int) -> int:
        rows = 0
        i = 1
        coins_remainder = n
        while coins_remainder > 0:
            coins_remainder -= i
            if coins_remainder >= 0:
                i += 1
                rows += 1
        return rows



if __name__ == "__main__":
    s = Solution()
    print(s.arrangeCoins(5) == 2)
    print(s.arrangeCoins(8) == 3)
    print(s.arrangeCoins(1) == 1)