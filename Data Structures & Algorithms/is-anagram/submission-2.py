class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_dict = {}
        for letter_s in s:
            if letter_s not in s_dict:
                s_dict[letter_s] = 1
            else:
                s_dict[letter_s] += 1
        print(s_dict)
        t_dict = {}
        for letter_t in t:
            if letter_t not in t_dict:
                t_dict[letter_t] = 1
            else:
                t_dict[letter_t] += 1
        if s_dict == t_dict:
            return True
        else:
            return False