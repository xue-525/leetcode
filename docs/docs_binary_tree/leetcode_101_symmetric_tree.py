"""
LeetCode 101 - 对称二叉树（Symmetric Tree）

给你一个二叉树的根节点 root，检查它是否轴对称（即镜像对称）。

示例：root = [1,2,2,3,4,4,3]  ->  True
      root = [1,2,2,null,3,null,3]  ->  False
"""

from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode" = None, right: "TreeNode" = None):
        self.val = val
        self.left = left
        self.right = right


# ---------------------------------------------------------------------------
# 最优解：递归，比较"镜像"的两棵子树
# 时间复杂度 O(n)，空间复杂度 O(h)
# ---------------------------------------------------------------------------
def is_symmetric(root: Optional[TreeNode]) -> bool:
    def is_mirror(a: Optional[TreeNode], b: Optional[TreeNode]) -> bool:
        if a is None and b is None:     # 同时为空 -> 对称
            return True
        if a is None or b is None:      # 只有一个为空 -> 不对称
            return False
        # 值相等，且 a 的左镜像 b 的右、a 的右镜像 b 的左
        return (a.val == b.val
                and is_mirror(a.left, b.right)
                and is_mirror(a.right, b.left))

    return root is None or is_mirror(root.left, root.right)


# ---------------------------------------------------------------------------
# 对照解：迭代（队列成对比较）
# ---------------------------------------------------------------------------
def is_symmetric_bfs(root: Optional[TreeNode]) -> bool:
    if root is None:
        return True
    q = deque([(root.left, root.right)])
    while q:
        a, b = q.popleft()
        if a is None and b is None:
            continue
        if a is None or b is None or a.val != b.val:
            return False
        q.append((a.left, b.right))     # 外侧配对
        q.append((a.right, b.left))     # 内侧配对
    return True


def build_tree(values):
    if not values:
        return None
    root = TreeNode(values[0])
    q = deque([root])
    i = 1
    while q and i < len(values):
        node = q.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i]); q.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i]); q.append(node.right)
        i += 1
    return root


if __name__ == "__main__":
    cases = [
        ([1, 2, 2, 3, 4, 4, 3], True),
        ([1, 2, 2, None, 3, None, 3], False),
        ([], True),
        ([1], True),
        ([1, 2, 2], True),
        ([1, 2, 3], False),
    ]
    for values, expected in cases:
        root = build_tree(values)
        r1 = is_symmetric(root)
        r2 = is_symmetric_bfs(root)
        status = "OK" if r1 == r2 == expected else "FAIL"
        print(f"{status} {values} -> 递归={r1} BFS={r2}")
