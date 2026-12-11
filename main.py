"""Minimum Spanning Tree Blitz -- fastest exact solver.

Reads the single graph file in /input, runs Kruskal's algorithm with an
iterative union-find (path halving + union by size) over exact Python
integers, and writes the MST total weight (or -1 if disconnected) to
/output/<id>.out. Standard input/output are not used.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def main():
    names = os.listdir(INPUT_DIR)
    in_name = names[0]
    with open(os.path.join(INPUT_DIR, in_name), "rb") as f:
        data = f.read()

    # Fast bulk parse: every number is a plain decimal integer.
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    # Edges as (weight, u, v) so a plain list sort orders by weight.
    edges = [(nums[i + 2], nums[i], nums[i + 1])
             for i in range(2, 2 + 3 * m, 3)]
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1

    for w, u, v in edges:
        # find(u) with path halving
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        # find(v) with path halving
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            # union by size: attach the smaller tree under the larger
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break

    ans = total if taken == need else -1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    stem = in_name[:-3] if in_name.endswith(".in") else in_name
    with open(os.path.join(OUTPUT_DIR, stem + ".out"), "w") as f:
        f.write(str(ans))
        f.write("\n")


if __name__ == "__main__":
    main()
