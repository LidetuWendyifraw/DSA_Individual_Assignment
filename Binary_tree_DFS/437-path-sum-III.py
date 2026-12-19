class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        def dfs(node, current_sum):
            if not node:
                return 0

            current_sum += node.val
            count = 1 if current_sum == targetSum else 0

            count += dfs(node.left, current_sum)
            count += dfs(node.right, current_sum)

            return count

        def count_paths(node):
            if not node:
                return 0

            return (
                dfs(node, 0)
                + count_paths(node.left)
                + count_paths(node.right)
            )

        return count_paths(root)