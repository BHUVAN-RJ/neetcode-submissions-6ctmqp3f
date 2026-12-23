# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

'''
both are less than root, one less and one more, one equal and one more/less
'''
class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        res = [root.val]
        def dfs(node):
            if not node:
                return
            
            if p.val < node.val < q.val or p.val > node.val > q.val or p.val == node.val or q.val == node.val:
                res[0] = node
                return
            elif p.val < node.val and q.val < node.val:
                dfs(node.left)
            else:
                dfs(node.right)
        
        dfs(root)
        return res[0]
                

        