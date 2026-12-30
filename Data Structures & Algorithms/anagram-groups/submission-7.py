class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dictionary_of_anagrams = {}
        for string in strs:
            alphabet = [0] * 26
            for char in string:
                alphabet[ord(char) - ord('a')] += 1

            anagram = tuple(alphabet)
            if anagram not in dictionary_of_anagrams:
                dictionary_of_anagrams[anagram] = []
            dictionary_of_anagrams[anagram].append(string)

        output = []
        for i in dictionary_of_anagrams:
            output.append(dictionary_of_anagrams[i])
        return output