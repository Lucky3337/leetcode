class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if not s:
            return True
        t_list = list(t)
        indexes = []
        for i in s:
            try:
                t_index = t_list.index(i)
            except ValueError:
                ...
            else:
                t_list[t_index] = None
                indexes.append(t_index)

            len_indexes = len(indexes)
            if len_indexes > 1:
                if indexes[len_indexes - 1] < indexes[len_indexes - 2]:
                    return False
        if not indexes or len(indexes) != len(s):
            return False
        return True


class SolutionT:
    def isSubsequence(self, s: str, t: str) -> bool:
        s_idx = 0
        for char in t:
            if s_idx == len(s):
                return True
            if char == s[s_idx]:
                s_idx += 1
        return s_idx == len(s)



if __name__ == "__main__":
    # s = Solution()
    # print(s.isSubsequence("abc", "ahbgdc") == True)
    # print(s.isSubsequence("axc", "ahbgdc") == False)
    # print(s.isSubsequence("b", "c") == False)
    # print(s.isSubsequence("axc", "ahbgdc") == False)
    s = SolutionT()
    print(s.isSubsequence("ab", "baab") == True)