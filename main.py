import os
from _heapq import heappop, heappush

INF = 1 << 62


def solve(nums):
    # nums: every integer of the file, parsed in one C-driven pass.
    # Each map: counting-sort its roads into flat arrays by start node,
    # then one Dijkstra seeded with all hubs at once. Heap entries pack
    # (distance, node) into one int: node < 8192, so key = dist<<13|node.
    answers = []
    i = 1
    for _ in range(nums[0]):
        n, m, s = nums[i], nums[i + 1], nums[i + 2]
        i += 3
        hubs = nums[i : i + s]
        i += s
        start = [0] * (n + 1)
        for j in range(i, i + 3 * m, 3):
            start[nums[j] + 1] += 1
        for v in range(n):
            start[v + 1] += start[v]
        to = [0] * m
        wt = [0] * m
        fill = start[:]
        for j in range(i, i + 3 * m, 3):
            u = nums[j]
            pos = fill[u]
            to[pos] = nums[j + 1]
            wt[pos] = nums[j + 2]
            fill[u] = pos + 1
        i += 3 * m

        dist = [INF] * n
        heap = []
        # Hub keys are just the node ids, since their distance is 0.
        for h in hubs:
            dist[h] = 0
            heappush(heap, h)
        reached = 0
        total = 0
        push = heappush
        pop = heappop
        while heap:
            key = pop(heap)
            u = key & 8191
            du = key >> 13
            if du != dist[u]:
                continue
            reached += 1
            total += du
            for pos in range(start[u], start[u + 1]):
                nd = du + wt[pos]
                v = to[pos]
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        answers.append(str(reached) + " " + str(total))
    return answers


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        nums = list(map(int, fh.read().split()))
    with open("/output/" + name[:-3] + ".out", "w") as fh:
        fh.write("\n".join(solve(nums)) + "\n")


main()
