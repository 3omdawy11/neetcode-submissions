# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def solution2(self, root, left, right):
        if not root:
            return True

        if not (left < root.val < right):
            return False

        return self.solution2(root.left, left, root.val) and self.solution2(root.right, root.val, right)


    def iterate(self, root):
        if root == None:
            return

        self.iterate(root.left)
        self.lst.append(root.val)
        self.iterate(root.right)

        return

    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        # self.lst = []
        # self.iterate(root)
        # for i in range(1, len(self.lst)):
        #     if self.lst[i] <= self.lst[i-1]:
        #         return False
        # return True

        return self.solution2(root, float('-inf'), float('inf'))