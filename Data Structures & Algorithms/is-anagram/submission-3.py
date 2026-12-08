from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!= len(t):
            return False

        # s_s = sorted(s)
        # s_t = sorted(t)

        # if s_s == s_t:
        #     return True
        # else:
        #     return False
        # freq = [0]*26
        # for i in range(len(s)):
        #     s_index = ord(s[i]) - ord('a')
        #     t_index = ord(t[i]) - ord('a')
        #     freq[s_index]+=1
        #     freq[t_index]-=1

        # for f in freq:
        #     if f != 0:
        #         return False
        # return True
        count_s = Counter(s)
        count_t = Counter(t)
        return count_s == count_t
