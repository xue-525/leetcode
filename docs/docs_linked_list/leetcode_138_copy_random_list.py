"""
LeetCode 138 - 随机链表的复制（Copy List with Random Pointer）

给你一个长度为 n 的链表，每个节点包含一个额外增加的随机指针 random，该指针
可以指向链表中的任何节点或空节点。请构造这个链表的深拷贝。

深拷贝应正好由 n 个全新节点组成，且每个新节点的 next 和 random 都应指向
拷贝链表中的新节点（而非原链表的节点）。
"""

from typing import Optional


class Node:
    def __init__(self, x: int, next: "Node" = None, random: "Node" = None):
        self.val = x
        self.next = next
        self.random = random


# ---------------------------------------------------------------------------
# 最优解：节点交织（interweaving），O(1) 额外空间
# 时间复杂度 O(n)，空间复杂度 O(1)（不计返回的新链表）
# ---------------------------------------------------------------------------
def copy_random_list(head: Optional[Node]) -> Optional[Node]:
    if head is None:
        return None

    # 1. 在每个原节点后面插入它的拷贝：A -> A' -> B -> B' -> ...
    curr = head
    while curr:
        copy = Node(curr.val, curr.next)
        curr.next = copy
        curr = copy.next

    # 2. 设置拷贝节点的 random：A'.random = A.random.next（即 A.random 的拷贝）
    curr = head
    while curr:
        if curr.random:
            curr.next.random = curr.random.next
        curr = curr.next.next

    # 3. 拆分两条链：恢复原链表，并抽出拷贝链表
    curr = head
    copy_head = head.next
    while curr:
        copy = curr.next
        curr.next = copy.next               # 恢复原链表
        copy.next = copy.next.next if copy.next else None  # 串起拷贝链表
        curr = curr.next

    return copy_head


# ---------------------------------------------------------------------------
# 对照解：哈希表（原节点 -> 新节点），更直观，空间 O(n)
# ---------------------------------------------------------------------------
def copy_random_list_hash(head: Optional[Node]) -> Optional[Node]:
    if head is None:
        return None
    mapping = {}
    curr = head
    while curr:                             # 第一趟：克隆所有节点
        mapping[curr] = Node(curr.val)
        curr = curr.next
    curr = head
    while curr:                             # 第二趟：连 next 与 random
        mapping[curr].next = mapping.get(curr.next)
        mapping[curr].random = mapping.get(curr.random)
        curr = curr.next
    return mapping[head]


def build(values, random_idx):
    """values: 值列表; random_idx: 每个节点 random 指向的下标(None 表示空)"""
    if not values:
        return None
    nodes = [Node(v) for v in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    for i, ri in enumerate(random_idx):
        nodes[i].random = nodes[ri] if ri is not None else None
    return nodes[0]


def serialize(head):
    """返回 [(val, random的val或None), ...] 便于比较"""
    res = []
    while head:
        res.append((head.val, head.random.val if head.random else None))
        head = head.next
    return res


if __name__ == "__main__":
    cases = [
        ([7, 13, 11, 10, 1], [None, 0, 4, 2, 0]),
        ([1, 2], [1, None]),
        ([], []),
        ([3, 3, 3], [None, 0, None]),       # 相同值，验证按身份而非值复制
    ]
    for values, ridx in cases:
        original = build(values, ridx)
        expected = serialize(original)
        got1 = serialize(copy_random_list(build(values, ridx)))
        got2 = serialize(copy_random_list_hash(build(values, ridx)))
        status = "OK" if got1 == got2 == expected else "FAIL"
        print(f"{status} {values} random={ridx} -> 交织={got1}")
