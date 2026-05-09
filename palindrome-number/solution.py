class Solution:
    def isPalindrome(self, x: int) -> bool:
        if str(x) == str(x)[::-1]:
            return True
        return False
    
number1 = -121
number2 = 121
number3 = 10

solution = Solution()
print(f"1: {solution.isPalindrome(number1)}")
print(f"2: {solution.isPalindrome(number2)}")
print(f"3: {solution.isPalindrome(number3)}")