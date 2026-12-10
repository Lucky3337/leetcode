from collections import deque


class Solution:

    mapping = {
        0: "0",
        1: "1",
        2: "2",
        3: "3",
        4: "4",
        5: "5",
        6: "6",
        7: "7",
        8: "8",
        9: "9",
        10: "a",
        11: "b",
        12: "c",
        13: "d",
        14: "e",
        15: "f",
    }

    def toHex(self, num: int) -> str:
        if num == 0:
            return str(num)

        if num < 0:
            num += 2 ** 32

        symbols = deque()
        while num > 0:
            num, remainder = divmod(num, 16)
            symbols.appendleft(self.mapping[remainder])
        result = "".join(symbols)
        return result


if __name__ == "__main__":
    print(f"{429:X}")
    s = Solution()
    print(s.toHex(26) == "1a")
    print(s.toHex(-1) == "ffffffff")
    print(s.toHex(-1))