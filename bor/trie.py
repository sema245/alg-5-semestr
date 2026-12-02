from typing import Iterator, Optional


class Node:
    __slots__ = ("children", "terminal", "count")

    def __init__(self) -> None:
        self.children: dict[str, "Node"] = {}
        self.terminal = False
        self.count = 0  # сколько слов проходит через вершину


class Trie:
    """Бор (префиксное дерево)."""

    def __init__(self) -> None:
        self.root = Node()
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def __contains__(self, word: str) -> bool:
        return self.search(word)

    def __iter__(self) -> Iterator[str]:
        return self.words_with_prefix("")

    def _find(self, prefix: str) -> Optional[Node]:
        node = self.root
        for ch in prefix:
            node = node.children.get(ch)
            if node is None:
                return None
        return node

    def insert(self, word: str) -> bool:
        """Добавляет слово. Возвращает False, если оно уже было."""
        if self.search(word):
            return False
        node = self.root
        node.count += 1
        for ch in word:
            node = node.children.setdefault(ch, Node())
            node.count += 1
        node.terminal = True
        self._size += 1
        return True

    def search(self, word: str) -> bool:
        """Есть ли слово целиком."""
        node = self._find(word)
        return node is not None and node.terminal

    def starts_with(self, prefix: str) -> bool:
        """Есть ли хоть одно слово с таким префиксом."""
        return self._find(prefix) is not None

    def count_prefix(self, prefix: str) -> int:
        """Сколько слов начинается с префикса."""
        node = self._find(prefix)
        return node.count if node else 0

    def delete(self, word: str) -> bool:
        """Удаляет слово. Возвращает False, если его не было."""
        if not self.search(word):
            return False
        node = self.root
        node.count -= 1
        path = []
        for ch in word:
            path.append((node, ch))
            node = node.children[ch]
            node.count -= 1
        node.terminal = False
        # убираем опустевшие ветки снизу вверх
        for parent, ch in reversed(path):
            if parent.children[ch].count == 0:
                del parent.children[ch]
            else:
                break
        self._size -= 1
        return True

    def words_with_prefix(self, prefix: str) -> Iterator[str]:
        """Все слова с данным префиксом в лексикографическом порядке."""
        start = self._find(prefix)
        if start is None:
            return
        stack = [(start, prefix)]
        while stack:
            node, acc = stack.pop()
            if node.terminal:
                yield acc
            for ch in sorted(node.children, reverse=True):
                stack.append((node.children[ch], acc + ch))

    def longest_common_prefix(self) -> str:
        """Наибольший общий префикс всех слов."""
        node, acc = self.root, []
        while len(node.children) == 1 and not node.terminal:
            ch, node = next(iter(node.children.items()))
            acc.append(ch)
        return "".join(acc)


if __name__ == "__main__":
    t = Trie()
    for w in ["car", "card", "care", "cat", "dog"]:
        t.insert(w)

    assert len(t) == 5
    assert "car" in t and "ca" not in t
    assert t.starts_with("ca") and not t.starts_with("x")
    assert t.count_prefix("car") == 3
    assert list(t.words_with_prefix("car")) == ["car", "card", "care"]
    assert list(t) == ["car", "card", "care", "cat", "dog"]
    assert not t.insert("car")
    assert t.delete("card") and not t.delete("card")
    assert t.count_prefix("car") == 2 and len(t) == 4
    t.delete("dog")
    assert t.longest_common_prefix() == "ca"
    print("ok")
