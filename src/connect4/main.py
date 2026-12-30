import numpy as np

# Grid 6 * 7 filled with 0 at start
# 0 - cell is empty
# 1 - cell is taken by Player 1
# 2 - cell is taken by Player 2

WIDTH, HEIGHT = 7, 6

grid = np.zeros((HEIGHT, WIDTH), dtype=int)

side = True

def main():
    global side
    running = True
    while running:
        print(grid)
        column_idx = int(input(f"Player {1 if side else 2}\nNumber 0 to 6 (-1 to exit):\n>> "))
        if column_idx == -1:
            exit(0)
        for i in range(HEIGHT):
            if grid[HEIGHT-i-1, column_idx] == 0:
                grid[HEIGHT-i-1, column_idx] = 1 if side else 2
                pos = i
                break
        else:
            print("Cannot put to this column")
            continue
        
        diag1 = np.diag(grid, k=column_idx+pos-5)
        diag2 = np.diag(np.fliplr(grid), k=(6-column_idx)+pos-5)
        line_hor = grid[5-pos, :]
        line_ver = grid[:, column_idx]

        lines = [diag1, diag2, line_hor, line_ver]

        # for line in lines:
        #     print(line)

        for line in lines:
            line = "".join(map(str, line))
            seraching_for = "1111" if side else "2222"
            if seraching_for in line:
                running = False
                print(grid)
                print(f"Player {1 if side else 2} win")
                break

        side = not side

if __name__ == "__main__":
    main()