class Solution:

    def encode(self, strs: List[str]) -> str:
        t = ""
        for string in strs:
            t += str(len(string)) + '#' + string
        return t
    def decode(self, s: str) -> List[str]:
        t = []
        int_t = ""
        i = 0
        while i < len(s):
            print(int_t)
            if s[i] == "#":
                start = i+1
                end = i + 1 + int(int_t)
                t.append(s[start:end])
                int_t = ""
                i = end
                continue
            int_t += s[i]
            i += 1
        return t