# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    ans = False

    def findSubroot(self, root, subRoot):
        if root == subRoot == None:
            return True

        if (root is None and subRoot is not None) or (root is not None and subRoot is None):
            return False

        if root.val != subRoot.val:
            return False

        return True and self.findSubroot(root.left, subRoot.left) and self.findSubroot(root.right, subRoot.right)

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root and not subRoot:
            return True

        if not root or not subRoot:
            return False

        if root.val == subRoot.val:
            rootTemp = root
            subRootTemp = subRoot
            self.ans = self.ans or self.findSubroot(rootTemp, subRootTemp)
            



        self.isSubtree(root.left, subRoot)
        self.isSubtree(root.right, subRoot)

        return self.ans