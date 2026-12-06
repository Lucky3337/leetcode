class Solution:
    def firstUniqChar(self, s: str) -> int:
        symbols_map = {}
        for index, _char in enumerate(s):
            symbol_data = symbols_map.get(_char, None)
            if not symbol_data:
                symbols_map[_char] = {
                    "last_index": index,
                    "count": 1
                }
            else:
                symbol_data["last_index"] = index
                symbol_data["count"] += 1

        for value in symbols_map.values():
            if value["count"] == 1:
                return value["last_index"]

        return -1


if __name__ == "__main__":
    s = Solution()

    print(s.firstUniqChar("loveleetcode") == 2)
    print(s.firstUniqChar("aabb") == -1)
    print(s.firstUniqChar("leetcode") == 0)