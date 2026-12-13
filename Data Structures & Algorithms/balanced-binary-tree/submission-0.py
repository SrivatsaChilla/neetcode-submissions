# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        def get_height(root):
            if not root:
                return[True,0]
            
            left_height = get_height(root.left)
            right_height = get_height(root.right)

            balanced = left_height[0] and right_height[0] and abs(left_height[1] - right_height[1]) <=1

            return [balanced, 1+ max(left_height[1], right_height[1])]
        return get_height(root)[0]
            