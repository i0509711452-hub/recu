# 1
def power (base,exponent):
    if exponent==0:
        return 1
    total=base*power(base,exponent-1)
    return  total
print(power(2,4))

# 2
def factorial(n):
    if n==0:
        return 1
    total= n * factorial(n-1)
    return total

# 3
def number_to_n(n):
    if n == 0:
        return []
    return number_to_n(n-1) + [n]
print(number_to_n(5))

# 4
def counr_items(lst):
    if lst==[]:
        return 0
    return counr_items(lst[1: ]) +1

print(counr_items(["a", "b", "c"]))



