class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [[0]*10 for i in range(9)]
        cols = [[0]*10 for i in range(9)]
        sqrs = defaultdict(list)

        for i in range(9):
            for j in range(9):
                num = board[i][j]
                if num == ".":
                    continue
                num = int(num)

                rows[i][num] += 1
                if rows[i][num] > 1:
                    return False

                cols[j][num] += 1
                if cols[j][num] > 1:
                    return False
                
                if num in sqrs[(i//3, j//3)]:
                    return False
                else:
                    sqrs[(i//3, j//3)].append(num)
        return True
