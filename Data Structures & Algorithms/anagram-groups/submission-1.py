class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        word_dict = {}
        for word in strs:
            alphabet = [0] * 26
            for letter in word:
                alphabet[ord(letter)-97]+=1
            key = tuple(alphabet)
            if key not in word_dict:
                word_dict[key] = []
            word_dict[key].append(word)
        final_list = []
        for values in word_dict.values():
                final_list.append(values)
        return final_list
        
      

                
        