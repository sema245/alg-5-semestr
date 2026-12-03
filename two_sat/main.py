import sys
from typing import Optional


class TwoSat:

    def __init__(self, n_vars: int) -> None:
        self.n = n_vars
        self.g: list[list[int]] = [[] for _ in range(2 * n_vars)]
        self.gt: list[list[int]] = [[] for _ in range(2 * n_vars)]  # транспонированный

    @staticmethod
    def _node(lit: int) -> int:
        return 2 * (lit - 1) if lit > 0 else 2 * (-lit - 1) + 1

    def add_clause(self, a: int, b: Optional[int] = None) -> None:
        u = self._node(a)
        v = u if b is None else self._node(b)
        self.g[u ^ 1].append(v)   # ¬a → b
        self.g[v ^ 1].append(u)   # ¬b → a
        self.gt[v].append(u ^ 1)
        self.gt[u].append(v ^ 1)

    def _scc(self) -> list[int]:
        """Косарайю. Номера компонент идут в топологическом порядке."""
        g, gt, N = self.g, self.gt, 2 * self.n

        # 1-й проход: порядок выхода вершин на исходном графе
        used = [False] * N
        order: list[int] = []
        for s in range(N):
            if used[s]:
                continue
            used[s] = True
            call = [(s, 0)]
            while call:
                v, i = call.pop()
                if i < len(g[v]):
                    call.append((v, i + 1))
                    to = g[v][i]
                    if not used[to]:
                        used[to] = True
                        call.append((to, 0))
                else:
                    order.append(v)

        # 2-й проход: обход транспонированного графа в обратном порядке выхода
        comp = [-1] * N
        cc = 0
        for s in reversed(order):
            if comp[s] != -1:
                continue
            comp[s] = cc
            stack = [s]
            while stack:
                v = stack.pop()
                for to in gt[v]:
                    if comp[to] == -1:
                        comp[to] = cc
                        stack.append(to)
            cc += 1
        return comp

    def solve(self) -> Optional[list[int]]:
        comp = self._scc()
        res = []
        for i in range(self.n):
            a, b = comp[2 * i], comp[2 * i + 1]
            if a == b:
                return None
            res.append(1 if a > b else 0)  # x истинно, если его компонента позже ¬x
        return res


def main() -> None:
    lines = sys.stdin.read().split("\n")
    n = int(lines[0])
    clauses = []
    max_var = 0
    for line in lines[1:n + 1]:
        lits = list(map(int, line.split()))
        if not lits:
            continue
        clauses.append(lits)
        max_var = max(max_var, *map(abs, lits))

    sat = TwoSat(max_var)
    for lits in clauses:
        sat.add_clause(*lits[:2])

    ans = sat.solve()
    print(-1 if ans is None else " ".join(map(str, ans)))


if __name__ == "__main__":
    main()
