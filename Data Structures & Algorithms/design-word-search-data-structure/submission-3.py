class TrieNode:
    def __init__(self):
        self.isWord: bool = False
        self.children: dict[str, {}] = {}

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curNode = self.root
        for letter in word:
            if letter not in curNode.children:
                curNode.children[letter] = TrieNode()
            curNode = curNode.children[letter]
        curNode.isWord = True

   
    # We check if the current letter we are looking for is in the nodes children
    # If it is we can check it and move on forward
    # IF its not we return False
    # If its a period, we know we can traverse through any of the options
    # So we do that we go through all of the options
    # But when doing that we turn it into a dfs for each of those options
    # so at that point we call a recursive dfs function to see if the first option works
    # if it works we return true from dfs and we check in our options loop if it worked
    # if it works we return true
    # Otherwise, we continue with the second option
    # If all fails outside that loop then we return false and we can't proceed to the next letter
   



    def search(self, word: str) -> bool:
        curNode = self.root
        def dfs(curNode: TrieNode, index: int, word:str) -> bool:
            if index == len(word) and curNode.isWord:
                return True
            elif index >= len(word) and not curNode.isWord:
                return False
            letter = word[index]
            if letter == ".":
                if not curNode.children:
                    return False
                for option in list(curNode.children.keys()):
                    optionNode = curNode.children[option]
                    found = dfs(optionNode, index + 1, word)
                    if found:
                        return True
                return False
            else:
                if letter in curNode.children:
                    optionNode = curNode.children[letter]
                    found = dfs(optionNode, index + 1, word)
                    return found
                else:
                    return False
                    

        for index, letter in enumerate(word):
            if letter == ".":
                if not curNode.children:
                    return False
                for option in list(curNode.children.keys()):
                    optionNode = curNode.children[option]
                    found = dfs(optionNode, index + 1, word)
                    if found:
                        return True
                return False
            else:
                if letter in curNode.children:
                    curNode = curNode.children[letter]
                else:
                    return False
        return curNode.isWord



        
            
