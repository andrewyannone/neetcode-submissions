class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()
        pattern_dict = {}
        tracker = set()
        if len(words) != len(pattern):
            return False
        for patt, word in zip(pattern, words):
            if word in tracker and patt not in pattern_dict:
                return False
            if patt not in pattern_dict:
                pattern_dict[patt] = word
                tracker.add(word)
            if pattern_dict[patt] != word:
                return False
        return True

        