class Solution:
    def isValid(self, s: str) -> bool:
        char_stack = []
        char_dict = {
            "]": "[",
            "}": "{",
            ")": "(",
        }
        if len(s) <= 1:
            return False
        for character in s:
            if character not in char_dict:
                char_stack.append(character)
                print("First Branch")
                print(char_stack)
                continue
            if len(char_stack) >= 1 and char_dict[character] == char_stack.pop():
                continue
            else:
                return False
        if not char_stack:
            return True
        return False

            

        