# LeetCode 208 - 实现 Trie（前缀树）（Implement Trie / Prefix Tree）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 208 |
| 难度 | 🟡 Medium |
| 标签 | 设计、字典树（Trie）、哈希表、字符串 |

设计并实现 **Trie（前缀树）**，支持：
- `insert(word)`：插入字符串。
- `search(word)`：查询是否插入过完整的 `word`。
- `startsWith(prefix)`：查询是否存在以 `prefix` 为前缀的字符串。

> **核心本质**：一句话——**Trie 是一棵"字符分叉树"，把字符串的公共前缀压缩成共享的路径**。每个节点代表"走到这里所拼出的前缀"，节点的孩子按下一个字符分叉，再用一个布尔标记 `is_end` 标识"某个单词正好在此结束"。查询/插入的时间只和**单词长度**有关，与已存单词数量无关——这是 Trie 相对哈希表的核心优势。

**示例：**
```
trie.insert("apple")
trie.search("apple")    -> true
trie.search("app")      -> false   （插过 apple，但没单独插过 app）
trie.startsWith("app")  -> true    （存在以 app 为前缀的词）
trie.insert("app")
trie.search("app")      -> true
```

---

## 二、核心知识点突破

### 1. 节点结构

每个 Trie 节点包含：
- `children`：到子节点的映射（字符 → 子节点）。可用字典 `{}`，也可用长度 26 的数组（仅小写字母时）。
- `is_end`：布尔，标记"是否有单词在此节点结束"。

根节点代表空前缀，不存字符。

### 2. 三个操作的统一套路：沿字符下行

- **insert**：从根开始，逐字符走；若没有对应子节点就新建；走到末尾把最后节点的 `is_end = True`。
- **search**：逐字符走；中途断路返回 False；走到末尾还要检查 `is_end`（必须是完整单词）。
- **startsWith**：和 search 一样走，但**不检查 `is_end`**，只要路径存在即可。

`search` 与 `startsWith` 唯一区别就是末尾要不要看 `is_end`。

### 3. `is_end` 为什么必不可少

光看"路径是否存在"无法区分"app 是完整单词"还是"app 只是 apple 的前缀"。`is_end` 正是用来标记"一个单词在此终结"，让 `search("app")` 在只插了 `apple` 时返回 False。

### 4. Trie vs 哈希表

哈希表 `set` 也能做 `search`（$O(L)$ 哈希），但**无法高效做前缀查询**（要遍历所有词）。Trie 的杀手锏是 `startsWith` 和"按前缀枚举/自动补全"，且天然共享公共前缀省空间。

---

## 三、简单粗暴解法（次优解 / 用集合存所有单词与前缀）

### 思路拆解

不建树，直接用两个 `set`：一个 `words` 存所有完整单词，一个 `prefixes` 存所有出现过的前缀。`insert` 时把单词加入 `words`，并把它的每一个前缀都加入 `prefixes`。这样 `search` 查 `words`、`startsWith` 查 `prefixes`，都是 $O(L)$ 哈希。

### Python3 代码

```python
class TrieNaive:
    def __init__(self):
        self.words = set()        # 完整单词集合
        self.prefixes = set()     # 所有前缀集合

    def insert(self, word: str) -> None:
        self.words.add(word)
        for i in range(1, len(word) + 1):
            self.prefixes.add(word[:i])   # 把每个前缀都登记（含完整词）

    def search(self, word: str) -> bool:
        return word in self.words

    def startsWith(self, prefix: str) -> bool:
        return prefix in self.prefixes
```

### 瓶颈分析

`search`/`startsWith` 都很快，但 **`insert` 的代价是 $O(L^2)$**：对长度 L 的单词，`word[:i]` 切片本身 $O(i)$，累加 $O(L^2)$；且 `prefixes` 集合**存储了所有前缀字符串，空间爆炸**——n 个平均长 L 的词需 $O(n L^2)$ 字符空间，完全没有利用"公共前缀共享"。Trie 把公共前缀合并，插入 $O(L)$、空间随真实分叉增长，才是正解。这个集合法适合单词短小、数量少的场景或快速原型。

---

## 四、最优解法思路（标准 Trie，Python3）

### 人类思考过程

1. 建一棵树，根代表空串，每条边代表一个字符。
2. 插入：沿字符走，缺孩子就建，末尾打 `is_end`。
3. 查询：沿字符走，断路即失败；完整查还要看末尾 `is_end`。

### 代码

```python
class TrieNode:
    __slots__ = ("children", "is_end")

    def __init__(self):
        self.children = {}        # 字符 -> TrieNode
        self.is_end = False       # 是否有单词在此结束


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()   # 缺则新建
            node = node.children[ch]             # 下行
        node.is_end = True                       # 标记单词结束

    def _walk(self, s: str):
        """沿字符走，返回终点节点；断路返回 None。"""
        node = self.root
        for ch in s:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_end   # 必须是完整单词

    def startsWith(self, prefix: str) -> bool:
        return self._walk(prefix) is not None     # 路径存在即可
```

### 思路小结

把 `search`/`startsWith` 共有的"沿路径下行"抽到 `_walk`，两者只在末尾是否检查 `is_end` 上分叉，代码干净。

---

## 五、复杂度深度剖析

| 操作 | 时间 | 空间 |
|------|------|------|
| `insert` | $O(L)$ | 最坏 $O(L)$ 新建节点（L=单词长度） |
| `search` | $O(L)$ | $O(1)$ |
| `startsWith` | $O(L)$ | $O(1)$ |

> **整体空间**：$O(\sum L_i)$ 上界（所有单词长度之和），但公共前缀共享后实际更省。所有操作时间**只依赖单词长度**，与已存单词数量无关——这正是 Trie 的核心价值。

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **`search` 漏检 `is_end`**：只判路径存在会把"app 是 apple 前缀"误判为完整单词。`search` 必须 `node.is_end`，`startsWith` 不需要。
2. **空字符串**：`insert("")` 会把根的 `is_end` 置真；`search("")` 相应为 True，`startsWith("")` 恒 True。按题意处理（通常约定不插空串）。
3. **重复插入同一单词**：幂等，`is_end` 重复置真无副作用。
4. **字符集**：若仅小写字母可用长度 26 数组替代字典，常数更小；含任意字符用字典更通用。

### 🔍 面试官可能的追问（Follow-up）

1. **「支持删除单词怎么做？」**
   → 沿路径走到末尾把 `is_end` 置 False；若要回收空节点，递归删除"无孩子且非 is_end"的节点。

2. **「支持通配符 `.`（LeetCode 211 添加与搜索单词）？」**
   → search 遇到 `.` 时对当前节点的**所有孩子**分别递归尝试，是 Trie + DFS。

3. **「前缀自动补全：返回所有以某前缀开头的单词？」**
   → 走到前缀终点节点，再 DFS 收集其子树中所有 `is_end` 路径。

4. **「为什么不直接用哈希表？」**
   → 哈希做精确查询可以，但前缀查询、按前缀枚举、公共前缀压缩都是 Trie 独有优势。

### 🔗 关联题目

- **LeetCode 211** 添加与搜索单词（带通配符的 Trie + DFS）
- **LeetCode 212** 单词搜索 II（Trie + 网格 DFS）
- **LeetCode 648** 单词替换（前缀匹配）
