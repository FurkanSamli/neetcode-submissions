class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sorted_strs = []

        for s in strs:
            sorted_strs.append(''.join(sorted(s)))


        seen = dict()

        for i,s in enumerate(sorted_strs):
            if s not in seen:
                seen[s] = [strs[i]]
            
            else:
                seen[s].append(strs[i])   

        groups = []

        for g in seen:
            groups.append(seen[g])

        return groups



        