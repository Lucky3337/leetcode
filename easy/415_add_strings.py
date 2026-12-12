from collections import deque

class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        i = len(num1) - 1
        j = len(num2) - 1

        carry = 0
        res = []
        while i >= 0 or j >= 0 or carry:
            d1 = int(num1[i]) if i >= 0 else 0
            d2 = int(num2[j]) if j >= 0 else 0

            number = d1 + d2 + carry
            carry, remainder = divmod(number, 10)
            res.append(str(remainder))

            i -= 1
            j -= 1

        return "".join(res[::-1])






if __name__ == "__main__":
    s = Solution()
    print(s.addStrings("11", "123") == "134")
    print(s.addStrings("456", "77") == "533")
    print(s.addStrings("0", "0") == "0")