"""Pure match validation for player swaps; no scoring or board mutation."""


def creates_match(board, source, target, types):
    if source == target:
        return False
    sy, sx = source
    ty, tx = target
    if abs(sy - ty) > 1 or abs(sx - tx) > 1:
        return False
    if not (0 <= sy < len(board) and 0 <= ty < len(board)):
        return False
    if not (0 <= sx < len(board[sy]) and 0 <= tx < len(board[ty])):
        return False
    a, b = board[sy][sx], board[ty][tx]
    if a == b or not (0 <= a < types and 0 <= b < types):
        return False
    swapped = [row[:] for row in board]
    swapped[sy][sx], swapped[ty][tx] = b, a
    for y, x in (source, target):
        value = swapped[y][x]
        for dy, dx in ((0, 1), (1, 0)):
            count = 1
            for sign in (-1, 1):
                yy, xx = y + dy * sign, x + dx * sign
                while (0 <= yy < len(swapped) and 0 <= xx < len(swapped[yy])
                       and swapped[yy][xx] == value):
                    count += 1
                    yy += dy * sign
                    xx += dx * sign
            if count >= 3:
                return True
    return False
