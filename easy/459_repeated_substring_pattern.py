class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        n = len (s)
        for i in range(1, (n // 2) + 1):
            symbol = s[0: i] * 2
            if n % i == 0 and s[:i] * (n // i) == s:
                return True
        return False




if __name__ == "__main__":
    s = Solution()
    # print(s.repeatedSubstringPattern("abab") == True)
    # print(s.repeatedSubstringPattern("ababba") == False)
    print(s.repeatedSubstringPattern("aaba") == False)
    # print(s.repeatedSubstringPattern("aba") == False)
    # print(s.repeatedSubstringPattern("abcabcabcabc") == True)