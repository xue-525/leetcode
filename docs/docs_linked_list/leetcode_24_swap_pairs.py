"""
LeetCode 24 - 两两交换链表中的节点（Swap Nodes in Pairs）

给你一个链表，两两交换其中相邻的节点，并返回交换后链表的头节点。
你必须在不修改节点内部的值的情况下完成本题（即，只能进行节点交换）。

示例：head = 1->2->3->4  ->  2->1->4->3
"""

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next


# ---------------------------------------------------------------------------
# 最优解：虚拟头 + 三指针迭代交换
# 时间复杂度 O(n)，空间复杂度 O(1)
# ---------------------------------------------------------------------------
def swap_pairs(head: Optional[ListNode]) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    prev = dummy                    # prev 指向待交换这一对的前驱

    # 必须存在成对的两个节点 first、second 才交换
    while prev.next and prev.next.next:
        first = prev.next
        second = prev.next.next

        # 交换：prev -> second -> first -> (second 原来的下一个)
        first.next = second.next
        second.next = first
        prev.next = second

        prev = first                # first 成为下一对的前驱
    return dummy.next


def build_list(values):
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_list(head):
    res = []
    while head:
        res.append(head.val)
        head = head.next
    return res


if __name__ == "__main__":
    cases = [
        ([1, 2, 3, 4], [2, 1, 4, 3]),
        ([], []),
        ([1], [1]),                     # 奇数个，末尾单节点不动
        ([1, 2, 3], [2, 1, 3]),
        ([1, 2, 3, 4, 5], [2, 1, 4, 3, 5]),
    ]
    for values, expected in cases:
        got = to_list(swap_pairs(build_list(values)))
        status = "OK" if got == expected else "FAIL"
        print(f"{status} {values} -> {got}")
