class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        main_array, second_array = (nums1, nums2) if len(nums1) >= len(nums2) else (nums2, nums1)
        intersection_array = []
        for value in main_array:
            if value in second_array:
                second_array.remove(value)
                intersection_array.append(value)
        return intersection_array


if __name__ == "__main__":
    s = Solution()
    print(s.intersect([1,2,3], [3,4,2]))
    print(s.intersect([4,9,5], [9,4,9,8,4]))