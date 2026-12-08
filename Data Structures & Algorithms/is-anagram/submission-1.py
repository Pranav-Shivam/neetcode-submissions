class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!= len(t):
            return False

        s_s = sorted(s)
        s_t = sorted(t)

        if s_s == s_t:
            return True
        else:
            return False