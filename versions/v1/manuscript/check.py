"""Check two-node cycle constructions on edgeless bases with integer arithmetic."""


def witness(p):
    if p == 1:
        return 4, [[1, 2, 3, 6, 7, 8, 5, 4]]
    if p == 3 or p % 4 == 2:
        return 2, [[1, 2, 3, 4]] + [
            [4*i + j for j in (1, 3, 2, 4)] for i in range(1, p)]
    if p % 4 == 0:
        n = 2
        signs = [1, -1, -1, 1] * (p // 4)
    else:
        r = p // 2
        n = 3*r*r - 2
        signs = [-1] * (r + 1) + [1] * r
    return n, [[3*i+2-s, 3*i+2, 3*i+2+s] for i, s in enumerate(signs)]


def check(p):
    n, rows = witness(p)
    length = len(rows[0])
    assert len(rows) == p and all(len(row) == length for row in rows)
    assert sorted(x for row in rows for x in row) == list(range(1, p*length+1))
    internal = set()
    for row in rows:
        internal.update((n+x, n+y) for x, y in zip(row, row[1:] + row[:1]))
    weights = [0] * (n+p*length+1)
    for x, y in internal:
        weights[x] -= y
        weights[y] += x
    nodes = set()
    joins = set()
    for x in range(n+1, len(weights)):
        k = abs(weights[x])
        assert 1 <= k <= n
        nodes.add(k)
        joins.add((x, k) if weights[x] > 0 else (k, x))
    assert len(nodes) == 2 and len(joins) == len(internal) == p*length
    for x, y in joins:
        weights[x] -= y
        weights[y] += x
    assert not any(weights)
    if p >= 5 and p % 2:
        r = p // 2
        assert sum(range(n+1, n+3*r+4)) == sum(range(n+3*r+4, n+6*r+4))
    return length


def check_maxima():
    """For each sign split, solve the balance equation for the base order."""
    from itertools import combinations
    cases = 0
    for p in range(3, 20, 2):
        r = p // 2
        for a in range(1, p+1):
            if p % a:
                continue
            mid = [3*a*i + a + j for i in range(p//a) for j in range(1, a+1)]
            total = sum(mid)
            maximum = 3*r*r - 2 - (a*a-1)//2
            orders = []
            for k in range(r+1):
                for smaller in combinations(mid, k):
                    n, rem = divmod(2*sum(smaller) - total, p-2*k)
                    if not rem and n >= 2*a:
                        orders.append(n)
            if maximum >= 2*a:
                assert max(orders) == maximum and orders.count(maximum) == 1
            else:
                assert not orders
            cases += 1
    print(cases, "odd count and step pairs agree with Proposition 2.")


if __name__ == '__main__':
    from collections import Counter
    print("Common lengths for two-node witnesses on edgeless bases, 1 <= p <= 200")
    print(sorted(Counter(check(p) for p in range(1, 201)).items()))
    print("All joined vertex weights are zero.")
    check_maxima()
