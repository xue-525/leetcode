"""
LeetCode 146 - LRU 缓存（LRU Cache）

请你设计并实现一个满足 LRU（最近最少使用）约束的数据结构。

实现 LRUCache 类：
- LRUCache(int capacity)  以正整数容量 capacity 初始化 LRU 缓存
- int get(int key)        若 key 存在返回其值，否则返回 -1
- void put(int key, int value)  插入或更新；若超出容量则逐出最久未使用的项

要求 get 和 put 均为平均 O(1) 时间复杂度。
"""


class DLinkedNode:
    """双向链表节点：缓存一个 key-value。"""

    def __init__(self, key: int = 0, value: int = 0):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


# ---------------------------------------------------------------------------
# 最优解：哈希表 + 双向链表
# - 哈希表 key -> 节点：O(1) 定位
# - 双向链表按使用新旧排序：头部最新，尾部最旧；O(1) 移动/删除节点
# get / put 均摊 O(1)
# ---------------------------------------------------------------------------
class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}                 # key -> DLinkedNode
        # 用伪头、伪尾哨兵简化边界：head <-> ... <-> tail
        self.head = DLinkedNode()
        self.tail = DLinkedNode()
        self.head.next = self.tail
        self.tail.prev = self.head

    # ---- 双向链表基础操作 ----
    def _remove(self, node: DLinkedNode) -> None:
        """从链表中摘除 node。"""
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_to_front(self, node: DLinkedNode) -> None:
        """把 node 插到头部（最新位置）。"""
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

    def _move_to_front(self, node: DLinkedNode) -> None:
        self._remove(node)
        self._add_to_front(node)

    # ---- 对外接口 ----
    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self._move_to_front(node)       # 访问即变最新
        return node.value

    def put(self, key: int, value: int) -> None:
        if key in self.cache:           # 已存在：更新值并移到最新
            node = self.cache[key]
            node.value = value
            self._move_to_front(node)
            return

        node = DLinkedNode(key, value)  # 新增
        self.cache[key] = node
        self._add_to_front(node)

        if len(self.cache) > self.capacity:     # 超容量：逐出最旧（尾部前一个）
            lru = self.tail.prev
            self._remove(lru)
            del self.cache[lru.key]


if __name__ == "__main__":
    # LeetCode 官方示例
    cache = LRUCache(2)
    out = []
    cache.put(1, 1)
    cache.put(2, 2)
    out.append(cache.get(1))    # 1
    cache.put(3, 3)             # 逐出 key 2
    out.append(cache.get(2))    # -1
    cache.put(4, 4)             # 逐出 key 1
    out.append(cache.get(1))    # -1
    out.append(cache.get(3))    # 3
    out.append(cache.get(4))    # 4
    expected = [1, -1, -1, 3, 4]
    print("OK" if out == expected else "FAIL", out)

    # 更新已有 key 不应增加容量
    c2 = LRUCache(2)
    c2.put(2, 1)
    c2.put(2, 2)
    print("OK" if c2.get(2) == 2 else "FAIL", c2.get(2))
    c2.put(1, 1)
    c2.put(4, 1)                # 逐出 key 2
    print("OK" if c2.get(2) == -1 else "FAIL", c2.get(2))
