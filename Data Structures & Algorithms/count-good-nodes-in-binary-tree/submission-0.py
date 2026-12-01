# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        gn = 0
        stk = [(root, float('-inf'))]

        while stk:
            node, lar = stk.pop()

            if node.val >= lar:
                gn += 1
            
            lar = max(lar, node.val)

            if node.right:
                stk.append((node.right, lar))
            if node.left:
                stk.append((node.left, lar))
        return gn
    