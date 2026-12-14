class SolutionOld:
    def licenseKeyFormatting(self, s: str, k: int) -> str:
        res = []
        count_dashes = 0
        symbols = 0
        for i in s:
            str_symbol = str(i).upper()
            if count_dashes == 0:
                if str_symbol != "-":
                    res.append(str_symbol)
                else:
                    res.append(str_symbol)
                    count_dashes += 1
            else:
                if symbols < k:
                    if str_symbol != "-":
                        res.append(str_symbol)
                        symbols += 1
                else:
                    if str_symbol == "-":
                        symbols = 0
                        res.append(str_symbol)
                    else:
                        symbols = 1
                        res.append(str_symbol)
        res_str = "".join(res)
        print(res_str)
        return res_str


class Solution:
    def licenseKeyFormatting(self, s: str, k: int) -> str:
        # 1. Удаляем все дефисы и переводим в верхний регистр
        clean = s.replace("-", "").upper()

        if not clean:
            return ""

        # 2. Вычисляем длину первой группы (остаток от деления; если 0 — берем k)
        first_len = len(clean) % k or k

        # 3. Добавляем первую группу в список
        groups = [clean[:first_len]]

        # 4. Нарезаем оставшуюся часть по k символов
        for i in range(first_len, len(clean), k):
            groups.append(clean[i:i + k])

        return "-".join(groups)



class SolutionLastVersion:
    def licenseKeyFormatting(self, s: str, k: int) -> str:
        clean = s.replace("-", "").upper()

        if not clean:
            return ""

        first_length =  len(clean) % k or k
        groups = [clean[:first_length]]

        for i in range(first_length, len(clean), k):
            groups.append(clean[i: i + k])

        res = "-".join(groups)
        return res










if __name__ == "__main__":
    s = SolutionN()
    print(s.licenseKeyFormatting("5F3Z-2e-9-w", 4) == "5F3Z-2E9W")
    print(s.licenseKeyFormatting("2-5g-3-J", 2) == "2-5G-3J")
    print(s.licenseKeyFormatting("2-4A0R74K", 4) == "24A0-R74K")
