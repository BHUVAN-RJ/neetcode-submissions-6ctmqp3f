# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


'''

[2,3]
'''
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        q = [root]
        res = []
        while q:
            curlen = len(q)
            level = []
            for i in range(curlen):
                curelem = q.pop(0)
                if curelem.left:
                    q.append(curelem.left)
                if curelem.right:
                    q.append(curelem.right)
                level.append(curelem.val)
            res.append(level)
        
        return res
                

        
        