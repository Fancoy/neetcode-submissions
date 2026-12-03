class Solution:
    def isPalindrome(self, x: int) -> bool:
        if  0 < x < 10:
            return True
        if x < 0:
            return False
        
        temp_x = x
        counter = 0
        while(temp_x >= 10):
            temp_x = temp_x // 10
            counter += 1
        temp_x = x
        a = 0
        
        while (temp_x > 0):
            a += (temp_x % 10) * (10 ** counter)
            temp_x = temp_x // 10
            counter -=1

        if a == x:
            return True
        else:
            return False

        