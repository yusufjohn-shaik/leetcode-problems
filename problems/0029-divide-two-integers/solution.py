class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        result=int(dividend/divisor)
        max=2147483647
        min=-2147483648
        if result>max:
            return max
        if result<min:
            return min
        return result
