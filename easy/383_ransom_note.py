class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        symbols = list(magazine)
        for symbol in ransomNote:
            if symbol in symbols:
                symbols.remove(symbol)
            else:
                return False
        return True


if __name__ == "__main__":
    s = Solution()
    print(s.canConstruct("a", "b") == False)
    print(s.canConstruct("aa", "ab") == False)
    print(s.canConstruct("aa", "aab") == True)