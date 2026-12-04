# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    ans = None

    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode: 

        if root.val == p.val or root.val == q.val:
            self.ans = root
            return root

        if root.val > q.val and root.val > p.val:
            return self.lowestCommonAncestor(root.left, p, q)

        elif root.val < q.val and root.val < p.val:
            return self.lowestCommonAncestor(root.right, p, q)

        else:
            self.ans = root
            return self.ans

        
            
