class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)

        for s in strs:
            sortedWord = ''.join(sorted(s))
            hashmap[sortedWord].append(s)
            
        return list(hashmap.values())