# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def findModeMy(self, root: TreeNode | None) -> list[int]:
        values = []
        res = []
        def inner(node):
            if not node:
                return
            val = node.val
            if val not in values:
                values.append(val)
            else:
                res.append(val)
            inner(node.left)
            inner(node.right)

        inner(root)
        return res

    def findMode(self, root: TreeNode | None) -> list[int]:
        self.curr_val = None
        self.curr_count = 0
        self.max_count = 0
        self.modes = []

        def inorder(node):
            if not node:
                return

            inorder(node.left)
            if node.val == self.curr_val:
                self.curr_count += 1
            else:
                self.curr_val = node.val
                self.curr_count = 1

            if self.curr_count > self.max_count:
                self.max_count = self.curr_count
                self.modes = [node.val]
            elif self.curr_count == self.max_count:
                self.modes.append(node.val)

            inorder(node.right)

        inorder(root)
        return self.modes



if __name__ == "__main__":
    s = Solution()
    print(s.findMode() == [])