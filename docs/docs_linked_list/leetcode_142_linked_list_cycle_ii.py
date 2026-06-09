"""
LeetCode 142 - 环形链表 II（Linked List Cycle II）

给定一个链表的头节点 head，返回链表开始入环的第一个节点。
如果链表无环，则返回 None。
"""

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next


# ---------------------------------------------------------------------------
# 最优解：快慢指针相遇 + 数学推导找入环点（Floyd 判圈算法）
# 时间复杂度 O(n)，空间复杂度 O(1)
# ---------------------------------------------------------------------------
def detect_cycle(head: Optional[ListNode]) -> Optional[ListNode]:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:                # 第一次相遇，确认有环
            # 关键：一个指针从头出发，一个从相遇点出发，同速前进，
            # 它们会恰好在入环节点相遇（数学证明见文档）
            ptr = head
            while ptr is not slow:
                ptr = ptr.next
                slow = slow.next
            return ptr
    return None                         # 无环


def build_cycle_list(values, pos: int):
    if not values:
        return None, None
    nodes = [ListNode(v) for v in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    entry = nodes[pos] if pos != -1 else None
    if pos != -1:
        nodes[-1].next = nodes[pos]
    return nodes[0], entry


if __name__ == "__main__":
    cases = [
        ([3, 2, 0, -4], 1),
        ([1, 2], 0),
        ([1], -1),
        ([], -1),
        ([1, 2, 3, 4, 5], 2),
    ]
    for values, pos in cases:
        head, entry = build_cycle_list(values, pos)
        got = detect_cycle(head)
        ok = got is entry
        shown = got.val if got else None
        print(f"{'OK' if ok else 'FAIL'} values={values} pos={pos} -> 入环值={shown}")
