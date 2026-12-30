class Solution:
    random_splitter = "thisIsARandomSplitter"
    def encode(self, strs: List[str]) -> str:
        encode_str = ""
        for index,str in enumerate(strs):
            encode_str += str
            encode_str += self.random_splitter
        return encode_str
    def decode(self, s: str) -> List[str]:
        decode_str = s.split(self.random_splitter)
        return decode_str[:-1]