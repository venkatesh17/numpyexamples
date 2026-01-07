def nthfibonacci(n):
    if n <= 1:
        return n
    return nthfibonacci(n - 1) + nthfibonacci(n - 2)

def fibonacciseries(n, memo={}):
    a = 0
    b = 1
    if n in memo:
        return memo[n]
    if n < 0:
        print("incorrect input")
    elif n == 0:
        return a
    elif n == 1:
        return b
    else:
        memo[n] = fibonacciseries(n-1, memo) + fibonacciseries(n-2, memo)
        return memo[n]

def get_fibonacci_series(n):
    return [fibonacciseries(i) for i in range(n)]

if __name__ == "__main__":
    n = 9
    print(n, "th Fibonacci Number: ", nthfibonacci(n))
    print(get_fibonacci_series(n))






