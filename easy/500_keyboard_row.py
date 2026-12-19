class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        """
        ["hello", "alaska", "dad", "peace"]

        first_row - "qwertyuiop"
        second_row - "asdfghjkl"
        third_row - "zxcvbnm"

        hello -> h (2), e (1) skip
        alaska -> a (a), l(2) .... [2]
        dad -> d (2), a (2), d (2) [2]
        """

        alphabet_map = {}

        for words_keyboard, group in (("qwertyuiop", 1), ("asdfghjkl", 2), ("zxcvbnm", 3)):
            for word in words_keyboard:
                alphabet_map[word] = group

        res = []
        for word in words:
            groups = set()
            for letter in word:
                groups.add(alphabet_map[str(letter).lower()])
            if len(groups) == 1:
                res.append(word)
        return res


if __name__ == "__main__":
    s = Solution()
    print(s.findWords(["Hello","Alaska","Dad","Peace"]) == ["Alaska","Dad"])