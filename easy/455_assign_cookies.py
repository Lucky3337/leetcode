class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()
        res = 0
        cookie = 0
        while res < len(g) and cookie < len(s):
            if s[cookie] >= g[res]:
                res += 1
            cookie += 1
        return res



if __name__ == "__main__":
    s = Solution()
    print(s.findContentChildren([1, 2, 3], [1, 1]) == 1)
    print(s.findContentChildren([1, 2], [1, 2, 3]) == 2)