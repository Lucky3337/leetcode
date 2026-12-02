class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        word_map = {}
        pattern_letters = list(pattern)
        used_pattern_letters = []
        s_pattern = ""
        for index, word in enumerate(s.split(" ")):
            if word_map.get(word):
                letter = word_map.get(word)
                s_pattern += word_map.get(word)
                try:
                    pattern_letters.remove(letter)
                except ValueError:
                    return False
            else:
                if not pattern_letters:
                    return False

                letter = pattern_letters.pop(0)
                if letter in used_pattern_letters:
                    return False

                used_pattern_letters.append(letter)
                word_map[word] = letter
                s_pattern += letter

        return pattern == s_pattern


if __name__ == "__main__":
    s = Solution()
    # print(s.wordPattern("abba", "dog cat cat dog") == True)
    # print(s.wordPattern("abbac", "dog cat cat dog") == False)
    # print(s.wordPattern("abbac", "dog cat cat fish") == False)
    # print(s.wordPattern("deadbeef", "d e a d b e e f") == True)
    print(s.wordPattern("abba", "dog dog dog dog") == False)