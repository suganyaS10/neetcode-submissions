class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output = []
        str_with_char_count = []
        for string in strs:            
            char_count = {}
            for s in string:
                char_count[s] = char_count[s] + 1 if s in char_count else 1
             
            str_with_char_count.append(char_count)
        
        grouped_anagrams = []
        visited = [False] * len(strs)
        for i in range(len(strs)):
            if visited[i]:
                continue
            
            str1 = strs[i]
            current_group = [str1]
            visited[i] = True
            
            for j in range(i + 1, len(strs)):
                str2 = strs[j]
                
                if len(str1) != len(str2):
                    continue
                
                if str_with_char_count[i] == str_with_char_count[j]:
                    current_group.append(str2)
                    visited[j] = True
            
            grouped_anagrams.append(current_group)
        return grouped_anagrams