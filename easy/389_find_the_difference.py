class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        if not s:
            return t

        t_symbols = list(t)
        for i in s:
            t_symbols.remove(i)
        return t_symbols[0]


if __name__ == "__main__":

    s = Solution()
    print(s.findTheDifference("abcd", "abcde") == "e")
    print(s.findTheDifference("", "y") == "y")
    print(s.findTheDifference("a", "aa") == "a")