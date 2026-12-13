import os
from glob import glob

path = glob(os.getenv('MAKEFUN_INPUT_DIR', '/input') + '/*.in')[0]
lines = iter(open(path))
answers = []
for _ in range(int(next(lines))):
    height, width = map(int, next(lines).split())
    border = '#' * (width + 2)
    grid = list(border + ''.join('#' + next(lines).strip() + '#' for _ in range(height)) + border)
    start = grid.index('S')
    end = grid.index('E')
    queue = [start]
    distance = {start: 0}
    for cell in queue:
        if cell == end:
            break
        for neighbor in (cell - 1, cell + 1, cell - width - 2, cell + width + 2):
            if grid[neighbor] != '#' and neighbor not in distance:
                distance[neighbor] = distance[cell] + 1
                queue.append(neighbor)
    answers.append(str(distance.get(end, -1)))
out = os.getenv('MAKEFUN_OUTPUT_DIR', '/output')
open(out + '/' + os.path.basename(path)[:-3] + '.out', 'w').write('\n'.join(answers) + '\n')
