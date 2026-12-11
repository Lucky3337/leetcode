class Solution:
    def longestPalindrome(self, s: str) -> int:
        mapping = {}
        input_s = list(s)
        for symbol in input_s:
            mapping[symbol] = mapping.get(symbol, 0) + 1

        max_palindrome_length = 0
        has_odd = False
        for quantity in mapping.values():
            if quantity % 2 == 0:
                max_palindrome_length += quantity
            else:
                max_palindrome_length += quantity - 1
                has_odd = True

        if has_odd:
            max_palindrome_length += 1

        return max_palindrome_length


if __name__ == "__main__":
    s = Solution()
    print(s.longestPalindrome("abccccdd") == 7)
    print(s.longestPalindrome("a") == 1)
    print(s.longestPalindrome("aaaaa") == 5)
    print(s.longestPalindrome("aaaAAaa") == 7)