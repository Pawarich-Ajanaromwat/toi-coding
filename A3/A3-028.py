map_size = input()
row = int(map_size.split()[0])
col = int(map_size.split()[1])

number_of_bombs = int(input())
bomb_positions = []
for _ in range(number_of_bombs):
    bomb_position = input()
    bomb_row = int(bomb_position.split()[0])
    bomb_col = int(bomb_position.split()[1])
    bomb_positions.append((bomb_row, bomb_col))

#print(bomb_positions)

grid = []
for r in range(row):
    grid_row = []
    for c in range(col):
        if (r, c) in bomb_positions:
            grid_row.append('x')
        else:
            grid_row.append(0)
    grid.append(grid_row)

#print(grid)

directions = [(-1, -1), (-1, 0), (-1, 1),
              (0, -1),          (0, 1),
              (1, -1), (1, 0), (1, 1)]

for r in range(row):
    for c in range(col):
        if grid[r][c] == 'x':
            continue
        count = 0
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < row and 0 <= nc < col:
                if grid[nr][nc] == 'x':
                    count += 1
        grid[r][c] = count

# Print the final grid
for r in range(row):
    for c in range(col):
        print(grid[r][c], end=' ')
    print()