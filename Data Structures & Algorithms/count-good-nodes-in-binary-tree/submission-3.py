# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.count = 0
        def dfs(cur, highest):
            if not cur:
                return 
            if cur.val >= highest:
                highest = cur.val
                self.count += 1
            dfs(cur.left, highest)
            dfs(cur.right, highest)

        dfs(root, float('-inf'))
        return self.count