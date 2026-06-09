"""
LeetCode 25 - K 个一组翻转链表（Reverse Nodes in k-Group）

给你链表的头节点 head，每 k 个节点一组进行翻转，请你返回修改后的链表。
k 是正整数，且小于或等于链表的长度。如果节点总数不是 k 的整数倍，那么请将
最后剩余的节点保持原有顺序。

示例：head = 1->2->3->4->5, k = 2  ->  2->1->4->3->5
      head = 1->2->3->4->5, k = 3  ->  3->2->1->4->5
"""

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next


# ---------------------------------------------------------------------------
# 最优解：虚拟头 + 分组翻转（每组先探测是否够 k 个，再原地反转）
# 时间复杂度 O(n)，空间复杂度 O(1)
# ---------------------------------------------------------------------------
def reverse_k_group(head: Optional[ListNode], k: int) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    group_prev = dummy              # 上一组的末尾（即本组翻转前的前驱）

    while True:
        # 1. 从 group_prev 往后探测第 k 个节点 kth，不足 k 个则停止
        kth = group_prev
        for _ in range(k):
            kth = kth.next
            if kth is None:
                return dummy.next   # 剩余不足 k 个，保持原序
        group_next = kth.next       # 下一组的起点

        # 2. 反转本组 [group_prev.next, kth]，反转后让它接到 group_next
        prev, curr = group_next, group_prev.next
        while curr is not group_next:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        # 3. 接线：原本组头变成组尾，更新 group_prev 到本组新的末尾
        new_group_tail = group_prev.next   # 翻转后这是本组末尾
        group_prev.next = kth              # 本组新头是原来的第 k 个
        group_prev = new_group_tail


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
        ([1, 2, 3, 4, 5], 2, [2, 1, 4, 3, 5]),
        ([1, 2, 3, 4, 5], 3, [3, 2, 1, 4, 5]),
        ([1, 2, 3, 4], 4, [4, 3, 2, 1]),
        ([1, 2, 3, 4, 5], 1, [1, 2, 3, 4, 5]),  # k=1 不变
        ([1], 1, [1]),
    ]
    for values, k, expected in cases:
        got = to_list(reverse_k_group(build_list(values), k))
        status = "OK" if got == expected else "FAIL"
        print(f"{status} {values} k={k} -> {got}")
