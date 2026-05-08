class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        else:
            s_chars_count = {}
            t_chars_count = {}
            for char in s:
                t_chars_count[char] = t_chars_count.get(char, 0) + 1
            for char in t:
                s_chars_count[char] = s_chars_count.get(char, 0) + 1

            if t_chars_count == s_chars_count:
                return True
            else:
                return False