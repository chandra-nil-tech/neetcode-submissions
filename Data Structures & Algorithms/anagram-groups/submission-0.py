class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        key_map = {}
        result = []

        for word in strs:
            key = "".join(sorted(word))
            key_map[key] = key_map.get(key, [])
            key_map[key].append(word)


        return list(key_map.values())

        

        