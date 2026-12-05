# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
        '''
        count_left = 0
        count_right = 0
        temp_root_left = root
        temp_root_right = root
        while temp_root_left:
            count_left +=1
            temp_root_left = temp_root_left.left
        while temp_root_right:
            count_right +=1
            temp_root_right = temp_root_right.right
        return max(count_right, count_left)
        '''
        #tree might zig zag can't do this
        #use dfs
        #if one level at a time skip, the second number but here       you're     going more than one level at a time and your counting
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root == None:
            return 0
        stack = [(root, 1)] #stack to represent depth 1
        count = 0
        while stack:
            node, depth  = stack.pop()
            count = max(count, depth)
            if node.left:
                stack.append((node.left, depth+1))
            if node.right:
                stack.append((node.right, depth+1))
        return count


                
                
            
            