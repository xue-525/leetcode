# LeetCode 23 - 合并 K 个升序链表（Merge k Sorted Lists）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 23 |
| 难度 | 🔴 Hard |
| 标签 | 链表、分治、堆（优先队列）、归并排序 |

将 `k` 个升序链表合并成一个升序链表返回。

> **核心本质**：本题是 [[leetcode_21_merge_two_sorted_lists]] 合并两个有序链表的**多路归并升级版**。朴素地"逐条合并进结果"是 $O(N\cdot k)$；两种最优思路把它降到 $O(N\log k)$：①**最小堆**——每次从 k 个链表头里取全局最小（堆顶）；②**分治**——两两合并、链表数对半减少。一句话——**k 路归并：用堆取最小，或分治两两合并**。

**示例：**
```
输入：lists = [[1,4,5], [1,3,4], [2,6]]
输出：1 → 1 → 2 → 3 → 4 → 4 → 5 → 6
```

---

## 二、核心知识点突破

### 1. 朴素解法为何慢？

把 k 条链表"一条接一条"合并进结果：第 `i` 次合并要扫已积累的 `i` 条长度。总复杂度约 $O(N\cdot k)$（`N` 为总节点数）。瓶颈在于"每次只消化一条、重复扫描结果"。

### 2. 解法一：最小堆（优先队列）

任意时刻，全局最小值一定在**某条链表的当前头部**。把 k 个头放进**最小堆**，每次弹出堆顶（全局最小）接到结果，再把它的后继入堆：

- 堆大小始终 ≤ k，每次出入堆 $O(\log k)$；
- 共 `N` 个节点，总计 $O(N\log k)$。

**关键工程细节**：堆元素用 `(节点值, 链表序号, 节点)` 三元组。加"链表序号"是为了在**值相等**时用序号比较，**避免 Python 去比较 `ListNode` 对象**（它没有定义 `<`，会抛 `TypeError`）。

### 3. 解法二：分治两两合并

把 k 条链表像归并排序那样**两两合并**：第一轮合并成 `k/2` 条，再 `k/4`……每轮链表数减半，共 $\log k$ 轮，每轮合并所有节点 $O(N)$，总计 $O(N\log k)$。

```
[L0 L1 L2 L3 L4]
 └merge┘ └merge┘ L4    -> [M0 M1 L4]
 └──merge──┘     L4    -> [M0' L4]
 └────merge───────┘    -> 结果
```

### 4. 两种解法对比

| 维度 | 最小堆 | 分治 |
|------|--------|------|
| 时间 | $O(N\log k)$ | $O(N\log k)$ |
| 空间 | $O(k)$（堆） | $O(1)$（迭代合并，不计递归） |
| 实现 | 需注意元组比较 | 复用 merge2，直观 |

---

## 三、最优解法思路（Python3）

### 解法一：最小堆

```python
import heapq

def merge_k_lists_heap(lists):
    heap = []
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))  # i 防止比较 ListNode

    dummy = ListNode()
    tail = dummy
    while heap:
        _, i, node = heapq.heappop(heap)    # 取全局最小
        tail.next = node
        tail = tail.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next
```

### 解法二：分治两两合并

```python
def merge_k_lists_divide(lists):
    if not lists:
        return None

    def merge2(l1, l2):
        dummy = ListNode(); tail = dummy
        while l1 and l2:
            if l1.val <= l2.val:
                tail.next, l1 = l1, l1.next
            else:
                tail.next, l2 = l2, l2.next
            tail = tail.next
        tail.next = l1 if l1 else l2
        return dummy.next

    while len(lists) > 1:               # 每轮两两合并，数量减半
        merged = []
        for i in range(0, len(lists), 2):
            l2 = lists[i + 1] if i + 1 < len(lists) else None
            merged.append(merge2(lists[i], l2))
        lists = merged
    return lists[0]
```

---

## 四、复杂度深度剖析

| 解法 | 时间 | 空间 | 说明 |
|------|------|------|------|
| 最小堆 | $O(N\log k)$ | $O(k)$ | 堆中至多 k 个元素；每个节点出入堆各一次 $O(\log k)$。 |
| 分治 | $O(N\log k)$ | $O(1)$ | $\log k$ 轮，每轮处理全部 N 个节点。 |
| 朴素逐条 | $O(N\cdot k)$ | $O(1)$ | 重复扫描已合并结果，超时风险。 |

> `N` 为所有节点总数，`k` 为链表条数。两种最优解殊途同归到 $O(N\log k)$。

---

## 五、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **空数组 `[]`**：返回 `None`。
2. **数组里含空链表 `[[]]` 或 `[[], [1]]`**：入堆前判 `if node`，分治里 merge2 能处理 `None`。
3. **堆比较 `ListNode` 报错**：值相等时若元组只有 `(val, node)`，Python 会尝试比较 `node`，抛 `TypeError: '<' not supported`。必须加唯一的"链表序号"作第二关键字。
4. **分治奇数条**：每轮配对时最后一条可能没有搭档，`l2 = None`，merge2 直接返回非空那条。
5. **稳定性**：`<=` 保证相等元素相对顺序，结果稳定。

### 🔍 面试官可能的追问（Follow-up）

1. **「堆和分治选哪个？」**
   → 时间同级。堆更通用（适合"流式不断来新链表"）、空间 $O(k)$；分治空间更省、常数更小。视场景而定。

2. **「数据量极大、单机放不下怎么办？」**
   → 外部多路归并：用堆做 k 路归并是外部排序合并阶段的标准做法，可扩展到磁盘/分布式。

3. **「与归并排序 148 的关系？」**
   → 148 排序链表的"合并"是 2 路；本题是 k 路。分治解法本质就是把 148 的思想用在"链表数组"上。

### 🔗 关联题目

- **LeetCode 21** 合并两个有序链表（本题的 2 路基础，见 `leetcode_21_merge_two_sorted_lists.md`）
- **LeetCode 148** 排序链表（归并排序，见 `leetcode_148_sort_list.md`）
- **LeetCode 347 / 215** 堆的典型应用（Top K / 第 K 大）
- **LeetCode 295** 数据流的中位数（双堆，优先队列进阶）
