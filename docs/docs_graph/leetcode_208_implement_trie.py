"""
LeetCode 208 - 实现 Trie（前缀树）

支持 insert / search / startsWith，时间均 O(L)（L=单词长度）。
"""


# ---------------------------------------------------------------------------
# 方法一（最优）：标准 Trie
# ---------------------------------------------------------------------------
class TrieNode:
    __slots__ = ("children", "is_end")

    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def _walk(self, s: str):
        node = self.root
        for ch in s:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_end

    def startsWith(self, prefix: str) -> bool:
        return self._walk(prefix) is not None


# ---------------------------------------------------------------------------
# 方法二（暴力/次优）：双集合存单词与所有前缀
# insert O(L^2)，空间 O(n*L^2)
# ---------------------------------------------------------------------------
class TrieNaive:
    def __init__(self):
        self.words = set()
        self.prefixes = set()

    def insert(self, word: str) -> None:
        self.words.add(word)
        for i in range(1, len(word) + 1):
            self.prefixes.add(word[:i])

    def search(self, word: str) -> bool:
        return word in self.words

    def startsWith(self, prefix: str) -> bool:
        return prefix in self.prefixes


if __name__ == "__main__":
    for cls in (Trie, TrieNaive):
        t = cls()
        t.insert("apple")
        results = [
            t.search("apple"),       # True
            t.search("app"),         # False
            t.startsWith("app"),     # True
        ]
        t.insert("app")
        results.append(t.search("app"))   # True
        expected = [True, False, True, True]
        status = "OK" if results == expected else "FAIL"
        print(f"{status} {cls.__name__} -> {results}")
