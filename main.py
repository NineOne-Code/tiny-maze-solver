import os
from glob import glob
from collections import deque

source = glob(os.environ.get('MAKEFUN_INPUT_DIR', '/input') + '/*.in')[0]
lines = iter(open(source))
answers = []
for case in range(int(next(lines))):
    rows, cols = map(int, next(lines).split())
    maze = [list(next(lines).strip()) for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            if maze[r][c] == 'S':
                start = (r, c)
            if maze[r][c] == 'E':
                end = (r, c)
    queue = deque([(start[0], start[1], 0)])
    maze[start[0]][start[1]] = '#'
    result = -1
    while queue:
        r, c, distance = queue.popleft()
        if (r, c) == end:
            result = distance
            break
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] != '#':
                maze[nr][nc] = '#'
                queue.append((nr, nc, distance + 1))
    answers.append(str(result))
target = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
open(target + '/' + os.path.basename(source)[:-3] + '.out', 'w').write('\n'.join(answers) + '\n')
