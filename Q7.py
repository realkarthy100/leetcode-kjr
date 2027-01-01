class Solution:
    def reverse(self, x: int) -> int:
        INT_MIN, INT_MAX = -2**31, 2**31 - 1

        sign = -1 if x < 0 else 1
        x = abs(x)

        rev = 0
        while x:
            rev = rev * 10 + x % 10
            x //= 10

        rev *= sign
        return rev if INT_MIN <= rev <= INT_MAX else 0
