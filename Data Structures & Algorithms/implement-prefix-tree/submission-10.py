class TrieNode:
    def __init__(self):
        self.children: dict[str, TrieNode] = {}
        self.isWord = False

class PrefixTree:

    # We start with a dictionary
    # When we insert we insert a character, and with that character we insert another dictionary as the value which holds that characters connections
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        cur_node = self.root
        for index, letter in enumerate(word):
            if letter not in cur_node.children:
                cur_node.children[letter] = TrieNode()
            cur_node = cur_node.children[letter]
        cur_node.isWord = True
        

    def search(self, word: str) -> bool:
        cur_node = self.root
        for letter in word:
            if letter not in cur_node.children:
                return False
            cur_node = cur_node.children[letter]
        return cur_node.isWord

    def startsWith(self, prefix: str) -> bool:
        cur_node = self.root
        for letter in prefix:
            if letter in cur_node.children:
                cur_node = cur_node.children[letter]
            else:
                return False
        return True
        
        