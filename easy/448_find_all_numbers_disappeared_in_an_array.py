class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        n = len(nums)
        disappeared = []
        set_nums = set(nums)
        for i in range(1, n + 1):
            if i not in set_nums:
                disappeared.append(i)
        return disappeared


if __name__ == "__main__":
    s = Solution()
    print(s.findDisappearedNumbers([4,3,2,7,8,2,3,1]) == [5, 6])
    print(s.findDisappearedNumbers([1,1]) == [2])