# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

'''
only left or right or left + right + middle
that is include root or not include root
have to have 2 values - including root and not including root
'''

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = [0]
        
        def dfs(node):
            if not node:
                return 0
            
            left = dfs(node.left)
            right = dfs(node.right)
            res[0] = max(left, right, left + right, res[0]) 
            return max(left, right) + 1
        
        dfs(root)
        return res[0]

        