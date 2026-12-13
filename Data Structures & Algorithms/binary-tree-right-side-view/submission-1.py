# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        q = collections.deque()
        res = []
        q.append(root)

        while q:
            qLen = len(q)
            subRes = []

            for i in range(qLen):
                node = q.popleft()
                if node:
                    subRes.append(node.val)
                    q.append(node.left)
                    q.append(node.right)

            if subRes:
                res.append(subRes[-1])
        
        return res