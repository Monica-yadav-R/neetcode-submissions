class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""

        for s in strs:
            encoded_string += str(len(s)) + "#" + s

        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_string = []
        i = 0

        while i < len(s):
            j = i

            # Find the delimiter
            while s[j] != "#":
                j += 1

            # Extract the length
            length = int(s[i:j])

            # Extract the original string
            word = s[j + 1 : j + 1 + length]

            decoded_string.append(word)

            # Move to the next encoded string
            i = j + 1 + length

        return decoded_string