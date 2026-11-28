class Solution:

    def encode(self, strs: List[str]) -> str:
        if strs == []:
            return "__special__"
        encoded_str = "*asdkfj9234nasdf93292348!!293".join(strs)
        return encoded_str
    def decode(self, s: str) -> List[str]:
        if s == "__special__":
            return []
        decoded_strs = s.split("*asdkfj9234nasdf93292348!!293")
        return decoded_strs
