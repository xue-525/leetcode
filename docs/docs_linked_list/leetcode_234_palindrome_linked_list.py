"""
LeetCode 234 - 回文链表（Palindrome Linked List）

给你一个单链表的头节点 head，请你判断该链表是否为回文链表。
如果是，返回 True；否则，返回 False。

回文：正着读和倒着读完全相同，例如 1 → 2 → 2 → 1。
"""

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next


# ---------------------------------------------------------------------------
# 方法一：转数组 + 双指针（最直观）
# 时间复杂度 O(n)，空间复杂度 O(n)
# ---------------------------------------------------------------------------
def is_palindrome_array(head: Optional[ListNode]) -> bool:
    vals = []
    while head:
        vals.append(head.val)
        head = head.next
    # 头尾双指针向中间夹逼比较
    left, right = 0, len(vals) - 1
    while left < right:
        if vals[left] != vals[right]:
            return False
        left += 1
        right -= 1
    return True


# ---------------------------------------------------------------------------
# 方法二：快慢指针找中点 + 反转后半段（推荐，O(1) 额外空间）
# 时间复杂度 O(n)，空间复杂度 O(1)
# ---------------------------------------------------------------------------
def is_palindrome_optimal(head: Optional[ListNode]) -> bool:
    if head is None or head.next is None:
        return True

    # 1. 快慢指针找中点：fast 走两步，slow 走一步
    #    循环结束时 slow 指向中间（偶数长度时为右中点的前一个）
    slow = fast = head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next

    # 2. 反转后半段链表（从 slow.next 开始）
    second_half = reverse(slow.next)

    # 3. 前半段与反转后的后半段逐一比较
    p1, p2 = head, second_half
    result = True
    while result and p2:        # 后半段较短，以它为终止条件
        if p1.val != p2.val:
            result = False
        p1 = p1.next
        p2 = p2.next

    # 4. （可选）恢复链表结构，避免副作用
    slow.next = reverse(second_half)

    return result


def reverse(head: Optional[ListNode]) -> Optional[ListNode]:
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev


# ---------------------------------------------------------------------------
# 辅助函数：列表 <-> 链表，方便测试
# ---------------------------------------------------------------------------
def build_list(values) -> Optional[ListNode]:
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_python_list(head: Optional[ListNode]):
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result


if __name__ == "__main__":
    cases = [
        ([1, 2, 2, 1], True),    # 偶数长度回文
        ([1, 2, 3, 2, 1], True), # 奇数长度回文
        ([1, 2], False),
        ([1], True),
        ([], True),
    ]
    for values, expected in cases:
        h1 = build_list(values)
        h2 = build_list(values)
        r1 = is_palindrome_array(h1)
        r2 = is_palindrome_optimal(h2)
        status = "OK" if r1 == r2 == expected else "FAIL"
        # 验证 optimal 方法没有破坏链表结构
        restored = to_python_list(h2)
        print(f"{status} {values} -> 数组法={r1} 最优法={r2} (恢复后={restored})")
