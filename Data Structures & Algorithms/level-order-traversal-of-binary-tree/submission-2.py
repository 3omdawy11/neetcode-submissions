# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    
    def getOrder(self, root):
        
        q = []
        q.append([root])

        lst = []
        lst.append([q[0][0].val])

        while q:
            #print(lst)
            tempVal = []
            tempNodes = []
            for node in q[0]:

                if node.left:
                    tempVal.append(node.left.val)
                    tempNodes.append(node.left)
                    
                if node.right:
                    tempVal.append(node.right.val)
                    tempNodes.append(node.right)
                    
            if len(tempVal) != 0:
                lst.append(tempVal)
                q.append(tempNodes)

            q.pop(0)
        
        return lst


    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        

        return self.getOrder(root) if root != None else []
