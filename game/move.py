
def merge_left(board):
    for r, row in enumerate(board):
        cur_row = [0 for _ in range(len(board))]
        idx = 0
        for i in range(len(row)):
            if board[r][i] == 0:
                continue
            if cur_row[idx] == 0:
                cur_row[idx] += board[r][i]
                continue
            if cur_row[idx] == board[r][i]:
                cur_row[idx] += board[r][i]
            elif cur_row[idx] != board[r][i]:
                cur_row[idx + 1] = board[r][i]
            idx += 1
        board[r] = cur_row

def merge_right(board):
    for r, row in enumerate(board):
        cur_row = [0 for _ in range(len(board))]
        idx = len(row) - 1
        for i in range(len(row) - 1, -1, -1):
            if board[r][i] == 0:
                continue
            if cur_row[idx] == 0:
                cur_row[idx] += board[r][i]
                continue
            if cur_row[idx] == board[r][i]:
                cur_row[idx] += board[r][i]
            elif cur_row[idx] != board[r][i]:
                cur_row[idx - 1] = board[r][i]
            idx -= 1
        board[r] = cur_row

def merge_top_col(arr):
    new_col = [0 for _ in range(len(arr))]
    idx = 0
    for i in range(len(arr)):
        if arr[i] == 0:
            continue

        if new_col[idx] == 0:
            new_col[idx] += arr[i]
            continue

        if new_col[idx] == arr[i]:
            new_col[idx] += arr[i]

        elif new_col[idx] != arr[i]:
            new_col[idx + 1] = arr[i]
        idx += 1
    return new_col
def merge_top(board):
    for c in range(len(board)):
        col = [board[r][c] for r in range(len(board))]
        new_col = merge_top_col(col)

        for r in range(len(board)):
            board[r][c] = new_col[r]

def merge_bottom_col(arr):
    new_col = [0 for _ in range(len(arr))]
    idx = len(new_col) - 1
    for i in range(len(arr) - 1, -1, -1):
        if arr[i] == 0:
            continue
        if new_col[idx] == 0:
            new_col[idx] += arr[i]
            continue
        if new_col[idx] == arr[i]:
            new_col[idx] += arr[i]
        elif new_col[idx] != arr[i]:
            new_col[idx - 1] = arr[i]
        idx -= 1
    return new_col

def merge_bottom(board):
    for c in range(len(board)):
        col = [board[r][c] for r in range(len(board))]
        new_col = merge_bottom_col(col)

        for r in range(len(board)):
            board[r][c] = new_col[r]