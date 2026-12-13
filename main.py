import os
from collections import deque
from pathlib import Path

input_dir = Path(os.environ.get('MAKEFUN_INPUT_DIR', '/input'))
output_dir = Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
input_file = next(input_dir.glob('*.in'))
lines = iter(input_file.read_text().splitlines())
answers = []
for _ in range(int(next(lines))):
    height, width = map(int, next(lines).split())
    grid = ''.join(next(lines) for _ in range(height))
    start = grid.index('S')
    end = grid.index('E')
    queue = deque([(start, 0)])
    visited = {start}
    distance = -1
    while queue:
        cell, steps = queue.popleft()
        if cell == end:
            distance = steps
            break
        row, column = divmod(cell, width)
        for y, x in ((row - 1, column), (row + 1, column),
                     (row, column - 1), (row, column + 1)):
            neighbor = y * width + x
            if 0 <= y < height and 0 <= x < width and grid[neighbor] != '#' and neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, steps + 1))
    answers.append(str(distance))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / (input_file.stem + '.out')).write_text('\n'.join(answers) + '\n')
