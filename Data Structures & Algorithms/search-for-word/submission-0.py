class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # neetcode solution
        ROWS, COLS = len(board), len(board[0])
        # using a set to append everytimea valid entry is there from the word in the board, to make sure we don't use the same tiles when making the path
        path = set()

        # r, c -> row and col of current tile
        # i -> current char of the word we're looking for
        def dfs(r, c, i):
            # if we reach the end of the word in the board, then word exists, so return True
            if i == len(word):
                return True
            # if r or c looking behind left or top edge
            # if r or c looking behind right or bottom edge
            # if current letter in word is NOT equal to the current letter in the board
            # if the current position in the board is already in the set (meaning we're looking at a position we looked at before)
            # in all of these cases, return False
            if (r < 0 or c < 0 or 
                r >= ROWS or c >= COLS or
                word[i] != board[r][c] or
                (r, c) in path):
                return False
            
            # add current position to the path
            path.add((r, c))
            # look down
            # look up
            # look right
            # look left
            # if any of the positions return True (meaning that one of them finds the last letter of the word in the board, then we've found our result)
            res = (dfs(r + 1, c, i + 1) or 
                   dfs(r - 1, c, i + 1) or
                   dfs(r, c + 1, i + 1) or
                   dfs(r, c - 1, i + 1))

            # remove current position since we've seen that position on the path, so remove it, backtrack back to the previous position for another branching path to take it from there
            # or will remove the final tile once the path has been found
            path.remove((r, c))
            return res
        
        # brute force checking all possible paths from each tile on the board, if returns True, then the word is found! if not, then return False
        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r, c, 0):
                    return True
        
        return False

