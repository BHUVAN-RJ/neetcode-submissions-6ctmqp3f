# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        que = [(p,q)]
        while que:
            p, q = que.pop(0)
            if not p and not q:
                continue
            if (p and not q) or (q and not p) or  p.val != q.val:
                return False

            
            que.append((p.left, q.left))
            que.append((p.right, q.right))
        
        return True
        