class Solution:
    def constructRectangle(self, area: int) -> list[int]:
        """
        1. L >= W.
        2. Area = L * W
        3. L - W -> as small as possible

        Return ar array [L, W]

        l=2, w=area/l => 2
        l=1 w=area/l => 4
        l=3 w=area/l => 1....
        l=4 w=area/l => 1
        l=5 w=area/l => 0.2
        """

        pairs = {}
        l = 1
        w = 2
        while w // 2 != 0:
            w = area / l
            if w % 1 == 0:
                delta = abs(int(l) - int(w))
                pairs[delta] = [l, int(w)]
            l += 1
        pairs = sorted(pairs.items(), key=lambda x: x[0])
        if len(pairs) > 0:
            pair = pairs[0][1]
            if pair[0] < pair[1]:
                return [pair[1], pair[0]]
            return pair
        return []




if __name__ == "__main__":
    s = Solution()
    print(s.constructRectangle(4) == [2, 2])
    print(s.constructRectangle(37) == [37, 1])
    print(s.constructRectangle(122122) == [427, 286])