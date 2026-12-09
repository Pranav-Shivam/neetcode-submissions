class Solution:
    def encode(self, strs: List[str]) -> str:
        parts = []
        for st in strs:
            # FIX 1: len(st) is an int, but "".join() only accepts strings.
            # Convert the length to str so the join no longer raises TypeError.
            parts.append(str(len(st)))
            parts.append("#")
            parts.append(st)

        return "".join(parts)

    def decode(self, s: str) -> List[str]:
        # FIX 2: use one consistent name (result) for the list; mixing
        # results/result caused a NameError.
        result = []
        i = 0
        while i < len(s):
            j = i
            # FIX 3: s[j].split("#") returns a list, which is always truthy,
            # so the loop never stopped at the delimiter and j ran past the end.
            # Compare the character to "#" instead.
            while s[j] != "#":
                j = j + 1

            length = int(s[i:j])
            start = j + 1
            end = start + length
            result.append(s[start:end])
            # Jump to the start of the next record.
            i = end
        return result
