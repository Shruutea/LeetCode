class Solution:
    def reverse(self, x: int) -> int:
        INT_MAX = 2**31 - 1       #  2147483647
        INT_MIN = -(2**31)       # -2147483648
        MAX_DIV_10 = INT_MAX // 10  #  214748364
        MIN_DIV_10 = -(abs(INT_MIN) // 10)  # -214748364

        sign = -1 if x < 0 else 1
        num = abs(x)
        rev = 0

        while num != 0:
            digit = num % 10
            num //= 10

            if sign == 1:
                if rev > MAX_DIV_10 or (rev == MAX_DIV_10 and digit > 7):
                    return 0
                rev = rev * 10 + digit
            else:
                # Track negative magnitude or signed value safely against 32-bit min
                signed_rev = -rev
                if signed_rev < MIN_DIV_10 or (signed_rev == MIN_DIV_10 and digit > 8):
                    return 0
                rev = rev * 10 + digit

        return sign * rev