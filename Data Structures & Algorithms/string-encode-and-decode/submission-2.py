class Solution:
    def encode(self, strs: List[str]) -> str:
        parts = []
        for st in strs:
            parts.append(str(len(st)))
            parts.append("#")
            parts.append(st)

        return "".join(parts)

    def decode(self, s: str) -> List[str]:

        result = []
        i = 0
        while i < len(s):
            j = i

            while s[j] != "#":
                j = j + 1

            length = int(s[i:j])
            start = j + 1
            end = start + length
            result.append(s[start:end])
            i = end
        return result
