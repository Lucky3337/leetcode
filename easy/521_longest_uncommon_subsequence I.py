class Solution:
    def findLUSlength(self, a: str, b: str) -> int:
        """
        a = aba, b = cdc --> 3
        a = aaa, b = bbb --> 3

        a = aaa, b = aaa --> -1
                      c
        a = aba, b = abc --> 2
        a -
        b


        """

        if a == b:
            return -1
        return max(len(a), len(b))


if __name__ == "__main__":
    s = Solution()
    print(s.findLUSlength("aaa", "bbb") == 3)
    print(s.findLUSlength("aba", "cdc") == 3)
    print(s.findLUSlength("aaa", "aaa") == -1)
    print(s.findLUSlength("aba", "abc") == 3)
    print(s.findLUSlength("ab", "abc") == 3)
