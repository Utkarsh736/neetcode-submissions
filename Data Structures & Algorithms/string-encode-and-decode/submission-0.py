class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0

        while i < len(s):
            j = s.index("#", i)
            size = int(s[i:j])
            i = j + 1
            result.append(s[i:i + size])
            i += size

        return result
