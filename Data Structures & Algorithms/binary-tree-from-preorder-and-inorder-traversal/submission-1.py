class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        inIndex = {val: i for i, val in enumerate(inorder)}
        self.pre = 0

        def build(l, r):

            if l > r:
                return None

            nodeNumber = preorder[self.pre]
            mid = inIndex[nodeNumber]

            self.pre += 1

            node = TreeNode(nodeNumber)

            node.left = build(l, mid - 1)
            node.right = build(mid + 1, r)

            return node
        
        return build(0, len(preorder) - 1)
