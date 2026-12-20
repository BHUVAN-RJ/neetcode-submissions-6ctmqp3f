# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        res = False

        def sametree(root1, root2):
            if not root1 and not root2:
                return True
            if (not root1 and root2) or (not root2 and root1) or (root1.val != root2.val):
                return False
            left = sametree(root1.left, root2.left)
            right = sametree(root1.right, root2.right)
            return left and right
        
        def dfs(node):
            nonlocal res
            if not node:
                return
            
            if node.val == subRoot.val:
                res = sametree(node, subRoot) if not res else res
            dfs(node.left)
            dfs(node.right)
            
        dfs(root)

        return res
            