for dataset in range(10):
    info = input().split()
    franchisees = int(info[0])
    days = int(info[-1])
    grid = []

    for j in range(days):
        row = input().split()
        for j in range(len(row)):
            row[j] = int(row[j])
        grid.append(row)

    bonuses = 0
    for row in grid:
        total = sum(row)
        if total % 13 == 0:
            bonuses = bonuses + total // 13

    for col_index in range(franchisees):
        total = 0

        for row_index in range(days):
            total = total + grid[row_index][col_index]
        if total % 13 == 0:
            bonuses = bonuses + total // 13
print(bonuses)