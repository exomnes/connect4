import numpy as np

grid = np.zeros((7, 6), dtype=int)

def main():
    while True:
        print(np.transpose(grid))
        column_idx = int(input("Number 0 to 6 (-1 to exit):\n>> "))
        if column_idx == -1:
            exit(0)
        column_sum = sum(grid[column_idx])
        if column_sum >= 6:
            print("Cannot put to this column")
            continue
        else:
            grid[column_idx][5 - column_sum] = 1

if __name__ == "__main__":
    main()