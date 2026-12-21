class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        """
        USA - True
        Flag - True
        leetcode - True
        
        LeetTe - False
        
        U S A
        
        if first is uppercase
            only first uppercase
            
            all letters uppercase
        
        if first lowercase
            and all with lowercase
            
        first_letter = U
        second_letter = S
        
        first_letter = U
        second_letter = s
        
        first_letter = u
        second_letter = S
        
        time complexity = O(n)
        space complexity = O(1)
                   
        """

        if len(word) <= 1:
            return True

        first = word[0]
        second = word[1]

        for i in range(1, len(word)):
            if first.isupper():
                if second.isupper() and str(word[i]).islower():
                    return False
                elif second.islower() and str(word[i]).isupper():
                    return False
            else:
                if str(word[i]).isupper():
                    return False

        return True



if __name__ == "__main__":
    s = Solution()
    print(s.detectCapitalUse("USA") == True)
    print(s.detectCapitalUse("FlaG") == False)