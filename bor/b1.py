from array import array

A = 26


class PersistentTrie:
    """Персистентный бор: версия = номер корня, вершины неизменяемы.

    Вершина 0 — пустая (все дети 0, cnt 0).
    """

    def __init__(self, capacity: int) -> None:
        # capacity — максимум вершин (включая пустую), память выделяется сразу
        self.ch = array("i", [0]) * (A * capacity)
        self.cnt = array("i", [0]) * capacity
        self.size = 1

    def _clone(self, node: int, delta: int) -> int:
        new = self.size
        self.size += 1
        self.ch[new * A:new * A + A] = self.ch[node * A:node * A + A]
        self.cnt[new] = self.cnt[node] + delta
        return new

    def _update(self, root: int, word: str, delta: int) -> int:
        ch = self.ch
        new_root = cur = self._clone(root, delta)
        old = root
        for c in word:
            i = ord(c) - 97
            old = ch[old * A + i]
            nxt = self._clone(old, delta)
            ch[cur * A + i] = nxt
            cur = nxt
        return new_root

    def insert(self, root: int, word: str) -> int:
        return self._update(root, word, 1)

    def delete(self, root: int, word: str) -> int:
        return self._update(root, word, -1)

    def count_prefix(self, root: int, prefix: str) -> int:
        ch = self.ch
        node = root
        for c in prefix:
            node = ch[node * A + ord(c) - 97]
            if not node:
                return 0
        return self.cnt[node]


def decrypt(s: str, k: int) -> str:
    k %= A
    if not k:
        return s
    return s.translate(_TABLES[k])


_TABLES = [
    {97 + i: 97 + (i - k) % A for i in range(A)} for k in range(A)
]


def solve(data: list[str]) -> list[int]:
    q = int(data[0])
    # каждый акт создаёт len(s)+1 вершин; суммарно <= Q + sum(len) + 1
    trie = PersistentTrie(q + sum(map(len, data)) + 2)
    roots = [0]
    last = 0
    out = []
    pos = 1
    for _ in range(q):
        t = data[pos]
        v = roots[int(data[pos + 1])]
        s = decrypt(data[pos + 2], last)
        pos += 3
        if t == "1":
            roots.append(trie.insert(v, s))
        elif t == "2":
            roots.append(trie.delete(v, s))
        else:
            last = trie.count_prefix(v, s)
            out.append(last)
            roots.append(v)
    return out


def main() -> None:
    with open("input.txt") as f:
        data = f.read().split()
    res = solve(data)
    with open("output.txt", "w") as f:
        f.write("\n".join(map(str, res)) + ("\n" if res else ""))


if __name__ == "__main__":
    main()
