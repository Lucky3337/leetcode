class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        places = {}
        for sc in sorted(score, reverse=True): # O(NlogN)
            count_items = len(places.items())
            if count_items < 3:
                if count_items == 0:
                    places[sc] = "Gold Medal"
                elif count_items == 1:
                    places[sc] = "Silver Medal"
                elif count_items == 2:
                    places[sc] = "Bronze Medal"
            else:
                places[sc] = str(count_items + 1)

        res = []
        for sc in score:
            res.append(places[sc])

        return res



if __name__ == "__main__":
    s = Solution()
    print(s.findRelativeRanks([5,4,3,2,1]) == ["Gold Medal","Silver Medal","Bronze Medal","4","5"])