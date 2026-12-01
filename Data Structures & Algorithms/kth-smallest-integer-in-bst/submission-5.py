# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.s = set()

        def dfs(node):
            if not node:
                return
            if node.val in self.s:
                return
            self.s.add(node.val)

            dfs(node.left)
            dfs(node.right)
        
        dfs(root)
        return (list(self.s)[k-1])