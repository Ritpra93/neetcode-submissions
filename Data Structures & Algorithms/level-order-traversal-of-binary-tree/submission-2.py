# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        '''
        if root == None:
            return []
        #going to use dfs again since we want to go down based on depth
        stack = [root]
        level_order_list = []
        while stack:
            cur_node = stack.pop()
            if cur_node.right and cur_node.left:
                if cur_node.right.val > cur_node.left.val:
                    stack.append(cur_node.left)
                    level_order_list.append(cur_node.left.val)
                elif cur_node.right.val < cur_node.left.val:
                    stack.append(cur_node.right)
                    level_order_list.append(cur_node.right.val)
                else:
                    stack.append(cur_node.right)
                    level_order_list.append(cur_node.right.val)
            if cur_node.right == None and cur_node.left:
                stack.append(cur_node.left)
                level_order_list.append(cur_node.left.val)
            if cur_node.left == None and cur_node.right:
                stack.append(cur_node.right)
                level_order_list.append(cur_node.right.val)
        return level_order_list
        ''' 
        #level by level should have used bfs
        #each level gets its own list oops
        if root == None:
            return []
        queue = deque([root])
        level_list = []
        while queue:
            level = []
            for i in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            level_list.append(level)
        return level_list
        

                







              





        