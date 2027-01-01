# neetcode solution
class TrieNode:
    def __init__(self):
        self.children = {}
        self.isWord = False

    def addWord(self, word):
        cur = self  # this is the root node

        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        
        cur.isWord = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()

        # place all words into the Trie
        for w in words:
            root.addWord(w)

        ROWS, COLS = len(board), len(board[0])

        # set of words with valid searches, we will not return duplicates
        res = set()
        # set of chars potentially being a word, to make sure they are not used again
        visit = set()

        # node -> current node we're looking at in the Trie
        # returns a bool, if the word is in the board or not
        # word -> what is the word so far from the path
        def dfs(r, c, node, word):
            # if outside bounds of the board, 
            # if current position is already visited in the path
            # if current char in board is not a child of the current node
            # all of these paths return back 
            if (r < 0 or c < 0 or
                r >= ROWS or c >= COLS or
                (r, c) in visit or
                board[r][c] not in node.children):
                return

            # add current position to path
            visit.add((r, c))

            # node will become its child if the current position is a valid letter to a word from the Trie 
            node = node.children[board[r][c]]
            # build current word from the path
            word += board[r][c]
            # if the node is the end of a word, then its a legitimate word found in the board, so add it to the result
            if node.isWord:
                res.add(word)

            # look up, down, right, left
            dfs(r + 1, c, node, word) 
            dfs(r - 1, c, node, word) 
            dfs(r, c + 1, node, word) 
            dfs(r, c - 1, node, word) 

            # backtracking, once the letter has been visited on the board, then remove it from the path for another path to happen
            visit.remove((r, c))
        
        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, root, "")
        
        return list(res)
