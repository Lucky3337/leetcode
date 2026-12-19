class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        next_greater = {}
        stack = []
        """
        [1]
        [1] 3 > 1 -> {1: 3}
        [4] 
        [4] 
        
        {1: 3}
        
        [-1, 3, -1] 
         
        """
        for num in nums2:
            while stack and num > stack[-1]:
                smaller_num = stack.pop()
                next_greater[smaller_num] = num
            stack.append(num)
        res = [next_greater.get(num, -1) for num in nums1]
        return res


if __name__ == "__main__":
    s = Solution()
    print(s.nextGreaterElement([4, 1, 2], [1, 3, 4, 2]) == [-1, 3, -1])
