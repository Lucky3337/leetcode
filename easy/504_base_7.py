class Solution:
    def convertToBase7(self, num: int) -> str:
        if num == 0:
            return "0"
        res = []
        is_negative = True if num < 0 else False
        num = abs(num)
        while num > 0:
            num, remainder = divmod(num, 7)
            res.append(str(remainder))
        print(res)
        res_str = "".join(res[::-1])
        if is_negative:
            res_str = "-" + res_str
        return res_str


if __name__ == "__main__":
    s = Solution()
    # print(s.convertToBase7(100) == "202")
    # print(s.convertToBase7(-7) == "-10")
    print(s.convertToBase7(0) == "0")