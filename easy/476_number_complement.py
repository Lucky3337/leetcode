class Solution:
    def findComplement(self, num: int) -> int:
        res = []
        while num > 0:
            num, remainder = divmod(num, 2)
            if remainder == 0:
                res.append(1)
            else:
                res.append(0)
        res_int = 0
        for index, i in enumerate(res):
            n = i * (2 ** index)
            res_int += n
        return res_int



if __name__ == "__main__":
    s = Solution()
    print(s.findComplement(5) == 2)
    print(s.findComplement(1) == 0)