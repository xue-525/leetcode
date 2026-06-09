# LeetCode 146 - LRU 缓存（LRU Cache）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 146 |
| 难度 | 🟡 Medium |
| 标签 | 设计、哈希表、双向链表 |

设计 LRU（最近最少使用）缓存：`get(key)` 命中返回值否则 -1；`put(key, value)` 插入/更新，超容量则逐出**最久未使用**的项。要求 `get`、`put` 均 **O(1)**。

> **核心本质**：这是一道**数据结构设计题**，考点是"如何同时做到 O(1) 查找 + O(1) 维护使用顺序"。单一结构都做不到——哈希表查得快但无序，链表有序但查得慢。答案是**哈希表 + 双向链表的组合**：哈希表 O(1) 定位节点，双向链表 O(1) 把节点移到"最新"或从"最旧"端逐出。一句话——**哈希表管查找，双向链表管新旧顺序**。

**示例：**
```
LRUCache cache = new LRUCache(2);
put(1,1); put(2,2); get(1)=1; put(3,3) 逐出2; get(2)=-1;
put(4,4) 逐出1; get(1)=-1; get(3)=3; get(4)=4
```

---

## 二、核心知识点突破

### 1. 为什么单一结构不够？

- **只用哈希表**：`get`/`put` O(1)，但无法知道"谁最久没用"——哈希表无序。
- **只用链表**：能按使用顺序排列，但查找某个 key 要 O(n) 遍历。

**组合**两者，取长补短：

| 需求 | 用谁 |
|------|------|
| 按 key 快速定位节点 | 哈希表 `key -> 节点` |
| O(1) 把节点移到最新 / 删最旧 | 双向链表 |

### 2. 为什么必须是"双向"链表？

要 O(1) **删除任意节点**，必须能直接拿到它的前驱来改指针。单向链表删除需先找前驱（O(n)）；**双向链表**节点自带 `prev`，删除 O(1)。这是选双向而非单向的根本原因。

### 3. 链表布局：头最新、尾最旧

约定**头部 = 最近使用，尾部 = 最久未使用**：

- `get` 命中 / `put` 更新 → 把该节点**移到头部**（变最新）。
- 容量超限 → 删除**尾部**节点（最旧）。

### 4. 伪头伪尾哨兵（dummy head/tail）

用两个不存数据的哨兵节点 `head`、`tail` 把真实节点夹在中间：`head <-> ... <-> tail`。这样插入头部、删除尾部都无需判空，边界统一——和链表题里 dummy 的作用一致。逐出的"最旧"节点就是 `tail.prev`。

### 5. 三个 O(1) 基础操作

```python
_remove(node)        # 摘除：node.prev.next = node.next; node.next.prev = node.prev
_add_to_front(node)  # 插到 head 后面
_move_to_front(node) # = _remove + _add_to_front
```

---

## 三、最优解法思路（Python3）

### 数据结构设计

- `cache: dict`：`key -> DLinkedNode`。
- 双向链表：`head`、`tail` 哨兵；节点存 `key`、`value`、`prev`、`next`。
  - 节点存 `key` 是为了**逐出时能反查并删除哈希表条目** `del cache[lru.key]`。

### 代码

```python
class DLinkedNode:
    def __init__(self, key=0, value=0):
        self.key, self.value = key, value
        self.prev = self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}                 # key -> 节点
        self.head, self.tail = DLinkedNode(), DLinkedNode()
        self.head.next, self.tail.prev = self.tail, self.head

    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_to_front(self, node):
        node.prev, node.next = self.head, self.head.next
        self.head.next.prev = node
        self.head.next = node

    def _move_to_front(self, node):
        self._remove(node)
        self._add_to_front(node)

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self._move_to_front(node)       # 访问即变最新
        return node.value

    def put(self, key: int, value: int) -> None:
        if key in self.cache:           # 已存在：更新 + 提到最新
            node = self.cache[key]
            node.value = value
            self._move_to_front(node)
            return
        node = DLinkedNode(key, value)  # 新增
        self.cache[key] = node
        self._add_to_front(node)
        if len(self.cache) > self.capacity:     # 超容量：逐出尾部最旧
            lru = self.tail.prev
            self._remove(lru)
            del self.cache[lru.key]
```

> **工程捷径**：Python 的 `collections.OrderedDict` 内部就是哈希表 + 双向链表，可用 `move_to_end` / `popitem(last=False)` 几行实现。但面试通常要求**手写**双向链表以展示底层理解。

---

## 四、复杂度深度剖析

| 操作 | 时间 | 解释 |
|------|------|------|
| `get` | $O(1)$ | 哈希表定位 + 双向链表 O(1) 移动。 |
| `put` | $O(1)$ | 哈希查找/插入 + 链表 O(1) 插入/删除。 |
| **空间** | $O(capacity)$ | 哈希表与链表各存至多 `capacity` 个节点。 |

---

## 五、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **更新已有 key 不能增加容量**：`put` 命中已存在 key 时只更新值并移到最新，**不要**走"新增 + 可能逐出"分支，否则会错误逐出。本题头号坑。
2. **逐出时同步删哈希表**：链表删了尾节点，必须 `del cache[lru.key]`，否则哈希表残留脏数据。**这就是节点要存 `key` 的原因**。
3. **容量为 0 / 1**：`capacity=0` 时任何 put 立即逐出；哨兵方案能正确处理。
4. **get 也算"使用"**：命中后必须移到头部，否则 LRU 顺序错乱。
5. **哨兵指针初始化**：`head.next = tail; tail.prev = head`，漏掉会断链。

### 🔍 面试官可能的追问（Follow-up）

1. **「实现 LFU 缓存（LeetCode 460）？」**
   → 按**访问频率**逐出最少使用的。需"频率 → 双向链表"再加一层哈希，维护最小频率指针，复杂度仍 O(1) 但实现更难。

2. **「线程安全怎么做？」**
   → 加锁（粗粒度互斥锁）或用并发数据结构；高并发下可分段锁降低竞争。

3. **「为什么不用单向链表 + 哈希？」**
   → 单向链表删除任意节点需 O(n) 找前驱；双向链表才能 O(1) 删除，这是硬性要求。

4. **「能否用 OrderedDict？」**
   → 可以，`move_to_end` + `popitem(last=False)`。但面试多要求手写以考察双向链表功底。

### 🔗 关联题目

- **LeetCode 460** LFU 缓存（频率维度的进阶设计）
- **LeetCode 706** 设计哈希映射（哈希表设计基础）
- **LeetCode 21** 合并两个有序链表（双向/单向链表指针操作，见 `leetcode_21_merge_two_sorted_lists.md`）
- **LeetCode 432** 全 O(1) 的数据结构（哈希 + 双向链表的综合设计）
