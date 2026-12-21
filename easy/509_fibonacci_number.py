class Solution:
    def fib(self, n: int) -> int:
        ...
        """
        0 0
        1 0 + 1
        2 1 + 0 = 1
        3 1 + 1 = 2
        4 2 + 1 = 3 
        5 3 + 2 = 5
        6 5 + 3 = 8
        7 8 + 5 = 12
        f(n-1) + f(n-2)
        
        
        """
        if n <= 1:
            return n

        prev2, prev1 = 0, 1

        for _ in range(2, n + 1):
            prev2, prev1 = prev1, prev2 + prev1

        return prev1


if __name__ == "__main__":
    s = Solution()
    print(s.fib(2) == 1)
    print(s.fib(3) == 2)
    print(s.fib(4) == 3)