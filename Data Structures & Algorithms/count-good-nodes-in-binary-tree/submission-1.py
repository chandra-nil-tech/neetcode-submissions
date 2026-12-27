# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        result = 1
        max_val = root.val


        def dfs(node, max_val):

            if not node:
                return 0
            count = 1 if node.val >= max_val else 0
            newMax = max(max_val, node.val)


            return count + dfs(node.left, newMax) + dfs(node.right, newMax)
        
        result = dfs(root, max_val)

        return result
            


        