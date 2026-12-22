# Fibonacci Series
# 0, 1, 1 , 2, 3, 5, 8, 13, 21, 34 ... 

# Find the fibonacci number:

class Solution:
    def func(self, num):
        if num == 0 or num == 1:
            return num
        return self.func(num-1) + self.func(num-2)

    def fib(self, n:int) -> int:
        return self.func(n)

n = Solution()
print(n.fib(0))
print(n.fib(1))
print(n.fib(9))


'''
TC = O(2^n)
SC = O(2^n)
'''