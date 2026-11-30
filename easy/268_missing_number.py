class Solution:
    def missingNumberOld(self, nums: list[int]) -> int:
        for index, num in enumerate(nums):
            if index + 1 <= len(nums) - 1:
                if nums[index + 1] - num > 1:
                    return num + 1

    def missingNumber(self, nums: list[int]) -> int:
        max_number = len(nums)
        for num in range(max_number + 1):
            print(num)
            if num not in nums:
                return num

if __name__ == "__main__":
    s = Solution()

    print(s.missingNumber([3, 0, 1]) == 2)
    print(s.missingNumber([0, 2, 3, 4]) == 1)
    print(s.missingNumber([0, 1]) == 2)
