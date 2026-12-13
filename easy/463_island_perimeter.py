class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        perimetr = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    if j - 1 >= 0:
                        left_side = grid[i][j - 1]
                        if not left_side:
                            perimetr += 1
                    else:
                        perimetr += 1
                    try:
                        right_side = grid[i][j + 1]
                    except IndexError:
                        perimetr += 1
                    else:
                        if not right_side:
                            perimetr += 1

                    if i - 1 >= 0:
                        top_side = grid[i - 1][j]
                        if not top_side:
                            perimetr += 1
                    else:
                        perimetr += 1

                    try:
                        bottom_side = grid[i + 1][j]
                    except IndexError:
                        perimetr += 1
                    else:
                        if not bottom_side:
                            perimetr += 1

        return perimetr


if __name__ == "__main__":
    s = Solution()
    print(s.islandPerimeter([[0,1,0,0],[1,1,1,0],[0,1,0,0],[1,1,0,0]]) == 16)
    print(s.islandPerimeter([[1]]) == 4)
    print(s.islandPerimeter([[1, 0]]) == 4)