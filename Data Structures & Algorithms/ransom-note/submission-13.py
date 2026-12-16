class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        magazine_dict = {}
        for letter in magazine:
            if letter not in magazine_dict:
                magazine_dict[letter] = 1
            else:
                magazine_dict[letter] += 1

        ransom_dict = {}
        for letter in ransomNote:
            if letter not in magazine_dict:
                return False
            if letter not in ransom_dict:
                ransom_dict[letter] = 1
            else:
                ransom_dict[letter] += 1
                
        for compare in ransom_dict:
            difference = magazine_dict[compare]-ransom_dict[compare]
            if difference < 0:
                return False
        return True


                