from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        word_dict = defaultdict(list)
        for word in strs:
            alphabet = [0] * 26
            for letter in word:
                alphabet[ord(letter)-97]+=1
            key = tuple(alphabet)
            word_dict[key].append(word)
        return list(word_dict.values())
        
      

                
        