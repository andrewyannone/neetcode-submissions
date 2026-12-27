class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        str_dict = {}
        taken_letter = set()
        for letter_s, letter_t in zip(s,t):
            if letter_s not in str_dict:
                if letter_t not in taken_letter:
                    str_dict[letter_s] = letter_t
                    taken_letter.add(letter_t)
                else:
                    return False
            elif str_dict[letter_s] != letter_t:
                return False
        return True
      
                
        
                

    
        