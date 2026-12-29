class Solution:
    def isPalindrome(self, s: str) -> bool:
        c="".join(ch.lower() for ch in s if ch.isalnum())
        return c == c[::-1]
