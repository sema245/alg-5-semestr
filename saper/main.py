import sys
from itertools import combinations

DIRS = [(di, dj) for di in (-1, 0, 1) for dj in (-1, 0, 1) if (di, dj) != (0, 0)]


class MinesweeperCNF:
    def __init__(self, grid: list[list[int]]) -> None:
        self.grid = grid
        self.n = len(grid)
        self.m = len(grid[0])
        self.ids: dict[tuple[int, int], int] = {}
        self.clauses: dict[tuple[int, ...], None] = {}  # dict хранит порядок и убирает дубли

    def _closed_neighbors(self, i: int, j: int) -> list[int]:
        res = []
        for di, dj in DIRS:
            a, b = i + di, j + dj
            if 0 <= a < self.n and 0 <= b < self.m and self.grid[a][b] == -1:
                if (a, b) not in self.ids:
                    self.ids[(a, b)] = len(self.ids) + 1
                res.append(self.ids[(a, b)])
        return res

    def _add(self, clause: tuple[int, ...]) -> None:
        self.clauses.setdefault(clause)

    def _constrain(self, k: int, vars_: list[int]) -> None:
        c = len(vars_)
        if k > c:                    
            self._add(())
            return
        for comb in combinations(vars_, k + 1):
            self._add(tuple(-v for v in comb))
        if k >= 1:
            for comb in combinations(vars_, c - k + 1):
                self._add(comb)

    def build(self) -> str:
        for k in range(9):
            for i in range(self.n):
                for j in range(self.m):
                    if self.grid[i][j] == k:
                        self._constrain(k, self._closed_neighbors(i, j))
        lines = [f"p cnf {len(self.ids)} {len(self.clauses)}"]
        for cl in self.clauses:
            lines.append(" ".join(map(str, cl + (0,))))
        return "\n".join(lines)


def main() -> None:
    data = sys.stdin.read().split()
    n, m = int(data[0]), int(data[1])
    vals = list(map(int, data[2:2 + n * m]))
    grid = [vals[i * m:(i + 1) * m] for i in range(n)]
    print(MinesweeperCNF(grid).build())


if __name__ == "__main__":
    main()
