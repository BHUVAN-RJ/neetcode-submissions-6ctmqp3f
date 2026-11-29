# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        stack = [(p, q)]
        res = True
        while stack:
            t1, t2 = stack.pop(0)
            if not t1 and not t2:
                continue
            elif (not t1 and t2) or ( not t2 and t1) or t1.val != t2.val:
                res = False
                break

            stack.append((t1.left, t2.left))
            stack.append((t1.right, t2.right))
        return res

            
        