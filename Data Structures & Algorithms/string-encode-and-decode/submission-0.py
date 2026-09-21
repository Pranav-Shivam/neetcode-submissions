class Solution:

    def encode(self, strs: List[str]) -> str:
        encode_str = ""
        for s in strs:
            en_str = str(len(s)) + "#" + s
            encode_str += en_str
        return encode_str

    def decode(self, s: str) -> List[str]:
        decode = []
        i = 0
        while i < len(s):
            j = s.index("#", i)
            en_length = int(s[i:j])
            en_str = s[j + 1 : j + 1 + en_length]
            decode.append(en_str)
            i = j + 1 + en_length
        return decode