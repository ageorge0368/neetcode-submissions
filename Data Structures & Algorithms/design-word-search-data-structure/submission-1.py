# neetcode solution
class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False
        
class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        
        cur.endOfWord = True
        
    def search(self, word: str) -> bool:
        # j -> starting index of the rest of the word after "." 
        def dfs(j, root):
            cur = root

            # range is from index j to the rest of the word
            for i in range(j, len(word)):
                c = word[i]
                if c == ".":
                    # for every child of current node, do dfs to search rest of the word
                    for child in cur.children.values():
                        # if dfs() returns True, then at least one word exists with the "." as the placeholder
                        if dfs(i + 1, child):
                            return True
                    # if dfs() doesn't return true, then the word DNE, so return False
                    return False
                else:
                    if c not in cur.children:
                        return False
                    cur = cur.children[c]
            
            # after the for loop, if the end of the word in the dictionary is True, then it exists, return True, else return False
            return cur.endOfWord
        
        # call dfs
        return dfs(0, self.root)
