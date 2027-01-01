# neetcode solution
class TrieNode:
    def __init__(self):
        # each node could have max 26 children, since there are 26 lowercase letters, hashmap for efficiency
        # key -> letter, value -> a TrieNode for that letter
        self.children = {}
        self.endOfWord = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        cur = self.root

        # for every letter in input word
        for c in word:
            # if the letter is not in current node's children, then make a new child for it
            if c not in cur.children:
                cur.children[c] = TrieNode()
            # ALWAYS traverse the child nodes!
            cur = cur.children[c]
        
        # reached end of the word, so mark last node as endOfWord
        cur.endOfWord = True

    def search(self, word: str) -> bool:
        cur = self.root

        for c in word:
            # if current letter not current node's child, then the word isn't in the trie, so return False
            if c not in cur.children:
                return False
            # ALWAYS traverse the child nodes!
            cur = cur.children[c]
        
        # now reached the end of the word, if that node now has not set endOfWord = True, then the word doesn't exist in the Trie (False), if it did, then return True
        return cur.endOfWord

    def startsWith(self, prefix: str) -> bool:
        cur = self.root

        for c in prefix:
            if c not in cur.children:
                return False
            # ALWAYS traverse the child nodes!
            cur = cur.children[c]
        
        # went through the whole prefix, so the prefix is valid, so return True
        return True
        