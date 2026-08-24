class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
      dict1 = {}
      for l in s:
        dict1[l] = dict1[l] + 1 if dict1.get(l) else 1

      dict2 = {}
      for l in t:
        dict2[l] = dict2[l] + 1 if dict2.get(l) else 1

      for letter in dict1:
        if not dict1[letter] == dict2.get(letter, 0):
          return False
      for letter in dict2:    
        if not dict2[letter] == dict1.get(letter, 0):
          return False  
      
      return True  
        
      
        