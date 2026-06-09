"""
LeetCode 141 - 环形链表（Linked List Cycle）

给你一个链表的头节点 head，判断链表中是否有环。
如果链表中存在环，返回 True；否则返回 False。
"""

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next


# ---------------------------------------------------------------------------
# 最优解：快慢指针（Floyd 判圈算法）
# 时间复杂度 O(n)，空间复杂度 O(1)
# ---------------------------------------------------------------------------
def has_cycle(head: Optional[ListNode]) -> bool:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next            # 慢指针每次走一步
        fast = fast.next.next       # 快指针每次走两步
        if slow is fast:            # 二者相遇 -> 有环
            return True
    return False                    # fast 到达链表末尾 -> 无环


# ---------------------------------------------------------------------------
# 测试辅助：根据 values 构链，pos 指定尾节点连回的下标（-1 表示无环）
# ---------------------------------------------------------------------------
def build_cycle_list(values, pos: int) -> Optional[ListNode]:
    if not values:
        return None
    nodes = [ListNode(v) for v in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if pos != -1:
        nodes[-1].next = nodes[pos]
    return nodes[0]


if __name__ == "__main__":
    cases = [
        ([3, 2, 0, -4], 1, True),
        ([1, 2], 0, True),
        ([1], -1, False),
        ([], -1, False),
        ([1, 2, 3, 4], -1, False),
    ]
    for values, pos, expected in cases:
        head = build_cycle_list(values, pos)
        got = has_cycle(head)
        status = "OK" if got == expected else "FAIL"
        print(f"{status} values={values} pos={pos} -> {got}")
