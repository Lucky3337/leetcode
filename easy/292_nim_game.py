class Solution:
    def canWinNim(self, n: int) -> bool:
        return n % 4 != 0



if __name__ == "__main__":
    s = Solution()
    print(s.canWinNim(3) == True)
    print(s.canWinNim(2) == True)
    print(s.canWinNim(1) == True)
    print(s.canWinNim(4) == False)
    print(s.canWinNim(5) == True)
    print(s.canWinNim(6) == True)
    print(s.canWinNim(7) == True)
    print(s.canWinNim(8) == False)
    print(s.canWinNim(9) == True)
    print(s.canWinNim(10) == True)
    print(s.canWinNim(11) == True)
    print(s.canWinNim(12) == False)