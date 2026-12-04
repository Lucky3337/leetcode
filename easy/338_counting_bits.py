class Solution:

    def countBits(self, n: int) -> list[int]:
        ans = [0] * (n + 1)
        for i in range(n + 1):
            ans[i] = ans[i // 2] + i % 2
        return ans


if __name__ == "__main__":
    s = Solution()
    print(s.countBits(5))
    print(1 // 2)