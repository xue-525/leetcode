# LeetCode 148 - 排序链表（Sort List）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 148 |
| 难度 | 🟡 Medium |
| 标签 | 链表、双指针、归并排序、分治 |

将链表按升序排列并返回。进阶要求 $O(n\log n)$ 时间、$O(1)$ 空间。

> **核心本质**：$O(n\log n)$ + 链表，几乎锁定**归并排序**。因为链表**不支持随机访问**，快排难以高效实现，而归并排序天然契合链表——拆分用**快慢指针找中点**，合并直接复用 [[leetcode_21_merge_two_sorted_lists]]。本题是"找中点 + 合并有序链表"两大基本功的合体。一句话——**归并排序链表：找中点拆半 → 递归排序 → 合并**。

**示例：**
```
输入：head = 4 → 2 → 1 → 3
输出：       1 → 2 → 3 → 4
```

---

## 二、核心知识点突破

### 1. 为什么是归并而非快排？

- **数组**排序可用快排（随机访问 partition 高效）。
- **链表**无法 $O(1)$ 随机访问，快排的 partition 退化；而归并排序只需顺序访问、拆分与合并都对链表友好，且能稳定达到 $O(n\log n)$。所以链表排序的标准答案是**归并**。

### 2. 三步走（自顶向下）

1. **找中点拆半**：快慢指针，`slow` 到中点，从中点断开成两条独立链表。
2. **递归排序**：分别对左右两半 `sort_list`。
3. **合并**：把两条有序链表合并（复用 21 题的 `merge`）。

### 3. 找中点的细节：`fast = head.next` 起步

```python
slow, fast = head, head.next
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
mid = slow.next
slow.next = None        # 断开！否则两半还连着，无限递归
```

让 `fast` 从 `head.next` 起步（而非 `head`），保证**偶数长度时 `slow` 落在左半的末尾**，这样 `slow.next` 是右半起点，拆分均衡、不会出现"左半空、右半全部"导致的死递归。

### 4. 务必断链 `slow.next = None`

拆分后必须把左半的尾 `next` 置空，让两条子链真正独立。漏掉这步，左右两半仍相连，递归永不终止——本题头号陷阱。

---

## 三、最优解法思路（Python3）

### 代码

```python
def sort_list(head: Optional[ListNode]) -> Optional[ListNode]:
    if head is None or head.next is None:   # 空或单节点已有序
        return head

    # 1. 快慢指针找中点并断开
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    mid = slow.next
    slow.next = None                        # 断链，分成两半

    # 2. 递归排序左右两半
    left = sort_list(head)
    right = sort_list(mid)

    # 3. 合并两个有序链表
    return merge(left, right)


def merge(l1, l2):
    dummy = ListNode()
    tail = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next, l1 = l1, l1.next
        else:
            tail.next, l2 = l2, l2.next
        tail = tail.next
    tail.next = l1 if l1 else l2
    return dummy.next
```

---

## 四、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(n\log n)$ | 递归树深度 $\log n$ 层，每层合并所有节点共 $O(n)$，合计 $O(n\log n)$。 |
| **空间** | $O(\log n)$ | 自顶向下递归栈深度 $\log n$。若用**自底向上**归并可做到严格 $O(1)$ 空间。 |

> **真正的 O(1) 空间**：自顶向下递归有 $O(\log n)$ 栈开销。若面试官严格要求 $O(1)$，需写**自底向上**（按子链长度 1,2,4,... 迭代合并），无递归栈。

---

## 五、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **空链表 / 单节点**：直接返回，是递归出口。漏判会对 `None.next` 报错。
2. **忘记断链 `slow.next = None`**：左右两半仍相连，递归无限循环、栈溢出。最高频错误。
3. **找中点起步位置**：`fast = head.next` 而非 `head`，保证偶数长度拆分均衡。若两者都从 `head` 起，`[2,1]` 会拆成"全部 + 空"导致死递归。
4. **稳定性**：归并是稳定排序，相等元素相对顺序不变（`<=` 保证）。`[3,3,1,1,2]` 可验证。

### 🔍 面试官可能的追问（Follow-up）

1. **「如何做到严格 O(1) 空间？」**
   → **自底向上归并**：先两两合并长度为 1 的子链，再 2、4、8……每轮遍历整链就地合并，无递归，空间 $O(1)$。代码更长但满足进阶。

2. **「为什么不用快排？」**
   → 链表无随机访问，快排 partition 难高效，且最坏 $O(n^2)$；归并对链表是更自然、更稳的选择。

3. **「能用其他 O(n log n) 排序吗？」**
   → 堆排序需随机访问，不适合链表；归并是链表排序的事实标准。

### 🔗 关联题目

- **LeetCode 21** 合并两个有序链表（本题 merge 子过程，见 `leetcode_21_merge_two_sorted_lists.md`）
- **LeetCode 23** 合并 K 个升序链表（分治 + 合并，见 `leetcode_23_merge_k_sorted_lists.md`）
- **LeetCode 876** 链表的中间结点（找中点子过程）
- **LeetCode 234** 回文链表（同样快慢指针找中点，见 `leetcode_234_palindrome_linked_list.md`）
