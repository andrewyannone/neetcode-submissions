class Solution:
    def fib(self, n: int, fib_dict=None) -> int:
        if fib_dict is None:
            fib_dict = {}
        if n in fib_dict:
            return fib_dict[n]
        if n == 0:
            return 0
        elif n == 1:
            return 1
        else:
            fib_dict[n] = self.fib(n-1, fib_dict) + self.fib(n-2, fib_dict)
        return fib_dict[n]
        
