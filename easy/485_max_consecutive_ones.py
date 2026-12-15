class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        maximus = []
        ones_sum = 0
        for i in nums:
            if ones_sum == 0:
                if i == 1:
                    ones_sum += i
            else:
                if i == 1:
                    ones_sum += i
                else:
                    maximus.append(ones_sum)
                    ones_sum = 0
        if ones_sum != 0:
            maximus.append(ones_sum)

        return max(maximus) if len(maximus) > 0 else 0


if __name__ == "__main__":
    s = Solution()
    print(s.findMaxConsecutiveOnes([1,1,0,1,1,1]) == 3)
    print(s.findMaxConsecutiveOnes([1,0,1,1,0,1]) == 2)
    print(s.findMaxConsecutiveOnes([0]) == 0)
    print(s.findMaxConsecutiveOnes([0, 0]) == 0)