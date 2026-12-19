class Solution:
    def findPoisonedDuration(self, timeSeries: list[int], duration: int) -> int:
        total_time = 0

        for i in range(len(timeSeries) - 1):
            # Добавляем либо полную длительность, либо время до следующей атаки
            total_time += min(duration, timeSeries[i + 1] - timeSeries[i])

        # Последняя атака всегда действует все duration секунд
        return total_time + duration





if __name__ == "__main__":
    s = Solution()
    print(s.findPoisonedDuration([1, 4], 2) == 4)
    print(s.findPoisonedDuration([1, 2], 2) == 3)
    print(s.findPoisonedDuration([1,2,3,4,5,6,7,8,9], 1) == 9)