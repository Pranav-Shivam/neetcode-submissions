from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # group = defaultdict(list)
        # for s in strs:
        #     sorted_s = sorted(s)
        #     group[tuple(sorted_s)].append(s)
        # return list(group.values())

        group = {}
        for word in strs:

            count = [0] * 26
            for ch in word:
                index = ord(ch) - ord('a')
                count[index] += 1
            

            key = tuple(count)
            if key not in group:

                group[key] = []
            group[key].append(word)
        return list(group.values())


        