# LeetCode 25 - K 个一组翻转链表（Reverse Nodes in k-Group）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 25 |
| 难度 | 🔴 Hard |
| 标签 | 链表、递归、指针操作 |

每 `k` 个节点一组进行翻转，返回修改后的链表。不足 `k` 个的尾部**保持原序**。不得改值，只能操作节点。

> **核心本质**：本题是 [[leetcode_206_reverse_linked_list]] 反转链表 + [[leetcode_24_swap_pairs]] 两两交换的**综合升级版**（24 即 `k=2` 特例）。难点有二：①每组翻转**前要先探测是否够 k 个**，不够则整组不动；②翻转后要正确**接线**——本组新头接到前驱、本组新尾接到下一组。一句话——**分组探测够不够 k，够则整组反转再接回主链**。

**示例：**
```
输入：head = 1 → 2 → 3 → 4 → 5，k = 2  →  2 → 1 → 4 → 3 → 5
输入：head = 1 → 2 → 3 → 4 → 5，k = 3  →  3 → 2 → 1 → 4 → 5
```

---

## 二、核心知识点突破

### 1. 整体框架：以"组"为单位推进

用 `group_prev` 记录**上一组的末尾**（即本组翻转前的前驱）。每轮处理一组：

1. **探测**：从 `group_prev` 往后数 `k` 个，找到第 k 个节点 `kth`；若中途遇到 `None`，说明剩余不足 k 个，**直接返回**（尾部保持原序）。
2. **反转**：把本组 `[group_prev.next, kth]` 这 k 个节点原地反转。
3. **接线**：本组翻转后，原来的组头变组尾、`kth` 变组头，重新连接前后。

### 2. 探测够不够 k 个

```python
kth = group_prev
for _ in range(k):
    kth = kth.next
    if kth is None:
        return dummy.next     # 不足 k 个，保持原序
group_next = kth.next         # 记下下一组起点
```

**先探测再翻转**是关键——如果先翻转再发现不够，就得回滚，麻烦且易错。

### 3. 反转本组：以 `group_next` 为"哨兵终点"

普通反转的终止是 `None`，这里要在本组末尾停下。技巧是把初始 `prev` 设为 `group_next`（下一组起点），反转时遇到 `curr is group_next` 即停。这样反转完，本组末尾节点的 `next` 已自动指向 `group_next`，省去单独接线：

```python
prev, curr = group_next, group_prev.next
while curr is not group_next:
    nxt = curr.next
    curr.next = prev
    prev = curr
    curr = nxt
```

### 4. 翻转后的接线与 group_prev 更新

```python
new_group_tail = group_prev.next   # 翻转前的组头，翻转后成了组尾
group_prev.next = kth              # 前驱接上本组新头 kth
group_prev = new_group_tail        # group_prev 移到本组新尾，准备下一组
```

理解 "原组头 = 新组尾" 是接线不出错的关键。

---

## 三、最优解法思路（Python3）

### 人类思考过程 → 代码逻辑

1. `dummy`，`group_prev = dummy`。
2. 循环：
   - 从 `group_prev` 探测第 k 个 `kth`，不足 k 返回；
   - 记 `group_next = kth.next`，以它为终点反转本组；
   - 接线：`group_prev.next = kth`，`group_prev = 原组头`。

### 代码

```python
def reverse_k_group(head: Optional[ListNode], k: int) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    group_prev = dummy

    while True:
        # 1. 探测本组第 k 个节点；不足 k 个则结束
        kth = group_prev
        for _ in range(k):
            kth = kth.next
            if kth is None:
                return dummy.next
        group_next = kth.next

        # 2. 反转本组 [group_prev.next, kth]，终点设为 group_next
        prev, curr = group_next, group_prev.next
        while curr is not group_next:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        # 3. 接线 + 更新 group_prev
        new_group_tail = group_prev.next   # 原组头 -> 新组尾
        group_prev.next = kth              # 前驱接新组头
        group_prev = new_group_tail
```

---

## 四、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(n)$ | 每个节点被探测一次、反转时被访问一次，常数倍线性。 |
| **空间** | $O(1)$ | 迭代原地反转，只用常数指针。递归写法则为 $O(n/k)$ 栈空间。 |

> 注意虽然有"探测"和"反转"两段看似重复的遍历，但每个节点参与的次数是常数，总体仍 $O(n)$。

---

## 五、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **节点数不是 k 的倍数**：尾部不足 k 个**保持原序**，如 `[1,2,3,4,5], k=2` → `[2,1,4,3,5]`。靠探测时遇 `None` 提前返回实现。
2. **`k == 1`**：等于不翻转，结果是原链表。代码天然成立。
3. **`k == 链表长度`**：整条反转，如 `[1,2,3,4], k=4` → `[4,3,2,1]`。
4. **接线方向错误**：忘记 "原组头变组尾"，会导致组与组之间断裂或成环。
5. **先翻转后探测**：若不先确认够 k 个就翻转，尾部不足时需回滚，极易出错——务必**先探测**。

### 🔍 面试官可能的追问（Follow-up）

1. **「不足 k 个时要求也翻转呢？」**
   → 去掉"遇 None 返回"的提前退出，最后一组无论几个都反转即可，逻辑更简单。

2. **「用递归怎么写？」**
   → 先反转前 k 个（同时探测够不够），再递归处理剩余链并接到本组尾。代码简洁但有 $O(n/k)$ 栈开销。

3. **「和 24 题的关系？」**
   → 24 是 `k=2` 的特例。掌握本题的"分组 + 反转 + 接线"模板后，24 可视为它的简化。

### 🔗 关联题目

- **LeetCode 206** 反转链表（本题的子过程，见 `leetcode_206_reverse_linked_list.md`）
- **LeetCode 24** 两两交换节点（`k=2` 特例，见 `leetcode_24_swap_pairs.md`）
- **LeetCode 92** 反转链表 II（反转指定区间 `[left, right]`）
- **LeetCode 234** 回文链表（反转 + 比较，见 `leetcode_234_palindrome_linked_list.md`）
