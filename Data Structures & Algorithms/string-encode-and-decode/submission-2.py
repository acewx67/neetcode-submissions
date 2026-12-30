class Solution:
    random_splitter = "thisIsARandomSplitter"
    def encode(self, strs: List[str]) -> str:
        encode_str = ""
        for str in strs:
            encode_str += f"{len(str)}#{str}"
        return encode_str
    def decode(self, s: str) -> List[str]:
        decode_strs = []
        i = 0
        while i < len(s):
            j = i
            length_sub_s = 0
            while j < len(s):
                if s[j] == "#":
                    # print(encode_str[i:j])
                    # print(int(encode_str[i:j]))
                    len_of_sub_string = int(s[i:j])
                    print(len_of_sub_string)
                    length_sub_s = len_of_sub_string
                    # print(len_of_sub_string)
                    # print(f"{j+1}      {j+len_of_sub_string}")
                    print(s[j+1:j+len_of_sub_string+1])
                    decode_strs.append(s[j+1:j+len_of_sub_string+1])
                    # pass
                    break
                j += 1
            i = j+length_sub_s+1
        return decode_strs