# 32 Road Networks: Fastest Python Shortest Paths

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/prisma-ui/road-networks-dec18/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/prisma-ui/road-networks-dec18/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Shortest distances from all dispatch hubs at once per map. Integers are
parsed in one pass, roads are counting-sorted into flat arrays by start
node, and Dijkstra runs with heap entries packed into single integers.

## Run

Reads the single file in `/input`, writes answers to `/output/<id>.out`.

```sh
python3 -P -s main.py
```

Python 3.13, standard library only, no dependencies.
