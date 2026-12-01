class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zero_count = 0
        for index, num in enumerate(nums):
            if nums[index - zero_count] == 0:
                nums.pop(index - zero_count)
                nums.append(0)
                zero_count += 1

        return nums



if __name__ == '__main__':
    s = Solution()
    # new_nums = s.moveZeroes(nums=[0, 1, 0, 3, 12])
    # expected_nums = [1, 3, 12, 0, 0]
    # print(f"expected_nums {expected_nums}")
    # print(f"new_nums {new_nums}")

    nums = [0, 0, 1]
    print(f"nums {nums}")
    new_nums = s.moveZeroes(nums=nums)
    expected_nums = [1, 0, 0]
    print(f"expected_nums {expected_nums}")
    print(f"new_nums {new_nums}")
