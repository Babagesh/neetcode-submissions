class PrefixTree:

    # We start with a dictionary
    # When we insert we insert a character, and with that character we insert another dictionary as the value which holds that characters connections
    def __init__(self):
        self.keys = {}

    def insert(self, word: str) -> None:
        cur_dict = self.keys
        for index, letter in enumerate(word):
            if index == len(word) - 1:
                if letter in cur_dict:
                    cur_dict[letter][1] = True
                else:
                    cur_dict[letter] = [{}, True]
            else:
                if letter not in cur_dict:
                    cur_dict[letter] = [{}, False]
                cur_dict, _ = cur_dict[letter]
        

    def search(self, word: str) -> bool:
        cur_dict = self.keys
        for index, letter in enumerate(word):
            if letter in cur_dict:
                cur_dict, isWord = cur_dict[letter]
                print(isWord)
                if index == len(word) - 1 and isWord:
                    return True
            else:
                return False
        return False

    def startsWith(self, prefix: str) -> bool:
        cur_dict = self.keys
        for letter in prefix:
            if letter in cur_dict:
                cur_dict, isWord = cur_dict[letter]
            else:
                return False
        return True
        
        