class Solution:
    def countSegments(self, s: str) -> int:
        res = s.split(" ")
        quantity = 0
        for symbol in res:
            if symbol not in (" ", ""):
                quantity += 1
        return quantity


if __name__ == "__main__":
    s = Solution()
    print(s.countSegments("") == 0)
    print(s.countSegments("   ") == 0)
    # print(len("      ".split(" ")))