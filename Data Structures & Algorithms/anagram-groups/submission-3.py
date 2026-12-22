class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        def freq_map(s):

            array = [0]*26
            for ch in s:
                val = ord(ch)-ord("a")
                array[val]+=1
            
            return tuple(array)
        
        mp = {}
        for s in strs:
            fmap = freq_map(s)
            if fmap in mp:
                mp[fmap].append(s)
            else:
                mp[fmap] = [s]
        
        return list(mp.values())
