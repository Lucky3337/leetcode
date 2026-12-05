class Solution:
    def reverseVowels(self, s: str) -> str:
        searching_values = ["a", "A", "e", "E", "i", "I", "o", "O", "u", "U"]
        searching_values_indexes = []
        for indx, symbol in enumerate(s):
            if symbol in searching_values:
                searching_values_indexes.append(indx)

        if not searching_values_indexes:
            return s
        i = 0
        left = searching_values_indexes[i]
        right = searching_values_indexes[-1]
        values = list(s)
        while left < right:
            values[left], values[right] = values[right], values[left]
            i += 1
            left = searching_values_indexes[i]
            right = searching_values_indexes[len(searching_values_indexes) -1 -i]
        return "".join(values)


if __name__ == "__main__":
    s = Solution()
    print(s.reverseVowels("IceCreAm") == "AceCreIm")
    print(s.reverseVowels("..",) == "..")
    print(s.reverseVowels("..,") == "..,")