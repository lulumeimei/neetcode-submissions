class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1 # 2 pointer left and right
        while l < r:
            while l < r and not s[l].isalnum():
                # move left + 1 until meeting a char is alphabet or a number
                # skip space and punctuations
                l += 1
            
            while l < r and not s[r].isalnum():
                # moving right - 1 (moving inward) until see the char is alphabet or a number
                r -= 1
            
            if s[l].lower() != s[r].lower():
                # compare the char of left and right pointer
                # if not same it is not a palindrome
                return False
            
            l, r = l +1, r - 1 # move each pointer in ward after each iteration
        return True
