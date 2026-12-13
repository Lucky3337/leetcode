class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        xor = x ^ y
        distance = 0

        while xor:
            distance += xor & 1
            xor >>= 1

        return distance


if __name__ == "__main__":
    s = Solution()
    print(s.hammingDistance(1, 4) == 2)
    print(s.hammingDistance(3, 1) == 1)
