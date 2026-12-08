# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

'''
 r > root > l 

'''
class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # 2 checks - if p in left and q in right or 
        # p == R or q == R ->  that is the LCA
        # is p < R and q > R -> that node is res

        res = root

        def dfs(node):
            nonlocal res
            if not node:
                return  
            if p == node or q == node:
                print("HERE", node.val)
                res = node
                return 
            
            if (p.val < node.val and q.val > node.val) or (p.val > node.val and q.val < node.val):
                res = node
                return
            
            dfs(node.left)
            dfs(node.right)
            return
        
        dfs(root)
        return res
            