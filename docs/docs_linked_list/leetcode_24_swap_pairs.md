# LeetCode 24 - 两两交换链表中的节点（Swap Nodes in Pairs）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 24 |
| 难度 | 🟡 Medium |
| 标签 | 链表、递归、指针操作 |

两两交换相邻节点，返回交换后的头节点。**不能修改节点的值**，只能改变指针指向。

> **核心本质**：这是一道**纯指针操作的细致活**——把每一对相邻节点 `(first, second)` 的指向重新接线，且必须借助这一对的**前驱 `prev`** 才能把交换后的结果接回主链。"不能改值"逼你真正去操作指针而非偷懒交换数据。用**虚拟头节点 + 三指针**逐对处理。一句话——**dummy 提供前驱，三步接线交换每一对**。

**示例：**
```
输入：head = 1 → 2 → 3 → 4
输出：       2 → 1 → 4 → 3
```

---

## 二、核心知识点突破

### 1. 为什么需要前驱 prev？

交换 `first` 和 `second` 后，`second` 成了这一对的新头，必须有人把它接上——这个"人"就是前一对的尾（或 dummy）。没有 `prev`，交换完的子段会和主链断开。所以用 `dummy` 给第一对也提供一个前驱。

### 2. 三步接线（核心）

设当前对为 `first = prev.next`、`second = prev.next.next`，目标是 `prev → second → first → (second 原来的后继)`：

```python
first.next = second.next   # ① first 接到 second 后面的节点（跨过 second）
second.next = first        # ② second 反过来指向 first
prev.next = second         # ③ prev 接上新的头 second
```

顺序要点：**先用 `second.next` 把 first 的新后继接好（①），再让 second 指向 first（②）**，否则 `second.next` 被覆盖后就找不到下一对的入口了。

### 3. 交换后更新 prev

交换完成后，`first`（原来的第一个）变成了这一对的**尾**，它就是下一对的前驱：`prev = first`。然后进入下一轮。

### 4. 循环条件 `prev.next and prev.next.next`

必须**成对**才交换。只有当 `prev` 后面还有两个节点时才进入循环；剩单个节点（奇数长度的末尾）时条件不成立，自然保持原序。

---

## 三、最优解法思路（Python3）

### 人类思考过程 → 代码逻辑

1. 建 `dummy`，`prev = dummy`。
2. 当 `prev.next` 和 `prev.next.next` 都存在时：
   - 取 `first`、`second`；
   - 三步接线交换；
   - `prev = first` 前移到这一对的尾。
3. 返回 `dummy.next`。

### 代码

```python
def swap_pairs(head: Optional[ListNode]) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    prev = dummy                    # prev 指向待交换这一对的前驱

    while prev.next and prev.next.next:
        first = prev.next
        second = prev.next.next

        first.next = second.next    # ① first 跨过 second
        second.next = first         # ② second 指向 first
        prev.next = second          # ③ prev 接上新头 second

        prev = first                # first 成为下一对的前驱
    return dummy.next
```

### 递归写法（简洁，空间 O(n)）

```python
def swap_pairs(head):
    if not head or not head.next:
        return head
    first, second = head, head.next
    first.next = swap_pairs(second.next)  # 递归处理后续
    second.next = first
    return second                         # second 是这一对的新头
```

---

## 四、复杂度深度剖析

| 解法 | 时间 | 空间 | 说明 |
|------|------|------|------|
| **迭代（推荐）** | $O(n)$ | $O(1)$ | 每对常数次指针操作，遍历一遍。 |
| 递归 | $O(n)$ | $O(n)$ | 递归深度 $n/2$，调用栈 $O(n)$。 |

---

## 五、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **空链表 / 单节点**：`[]`、`[1]` 原样返回。循环条件直接不成立。
2. **奇数个节点**：`[1,2,3]` → `[2,1,3]`，最后一个单节点保持不动。循环条件天然处理。
3. **三步接线顺序错误**：若先 `second.next = first` 再 `first.next = second.next`，则 `second.next` 已被改，`first` 接错位置。务必先用后改。
4. **忘记更新 prev**：`prev` 不前移会原地死循环或重复交换同一对。
5. **不能改值**：题目禁止 `first.val, second.val = second.val, first.val` 这种偷懒，必须真正操作指针。

### 🔍 面试官可能的追问（Follow-up）

1. **「推广到 K 个一组翻转（LeetCode 25）？」**
   → 本题是 `k=2` 的特例。一般化需先探测每组是否够 k 个，再整组反转，见 `leetcode_25_reverse_k_group.md`。

2. **「递归和迭代怎么选？」**
   → 递归代码极简但有 $O(n)$ 栈开销，链表很长可能栈溢出；迭代 $O(1)$ 空间，生产首选。

3. **「为什么强调不能改值？」**
   → 真实场景中节点可能携带大量数据或不可变对象，交换值不现实，必须练习指针操作能力。

### 🔗 关联题目

- **LeetCode 25** K 个一组翻转链表（本题的一般化，见 `leetcode_25_reverse_k_group.md`）
- **LeetCode 206** 反转链表（指针反转基础，见 `leetcode_206_reverse_linked_list.md`）
- **LeetCode 19** 删除倒数第 N 个节点（dummy + 多指针，见 `leetcode_19_remove_nth_from_end.md`）
