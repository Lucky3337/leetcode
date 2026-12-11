class SolutionTwo:
    def thirdMax(self, nums: list[int]) -> int:
        res = []
        for num in nums:
            if len(res) < 3:
                if num in res:
                    res.remove(num)
                else:
                    res.append(num)
            elif num in res:
                res.remove(num)
            else:
                current = None
                for index, distinct_max in enumerate(res):
                    if num > distinct_max:
                        current = index
                        break
                if current:
                    res[current] = num
        print(res)
        return res[len(res) - 1]


class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        res = []
        for num in nums:
            if num in res:
                continue

            res.append(num)
            res.sort(reverse=True)

            if len(res) > 3:
                res.pop()

        return res[2] if len(res) == 3 else res[0]



if __name__ == "__main__":
    s = Solution()
    print(s.thirdMax([3, 2, 1]) == 1)
    print(s.thirdMax([2, 2, 3, 1]) == 1)
    print(s.thirdMax([1, 2]) == 2)
    print(s.thirdMax([1, 2, 2]) == 2)