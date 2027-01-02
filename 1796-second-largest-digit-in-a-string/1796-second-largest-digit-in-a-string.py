class Solution:
    def secondHighest(self, s: str) -> int:
      
        l=[]
        for i in s:
            try:
                if int(i) not in l:
                    l.append(int(i))
            except:
                continue
        
        if len(set(l))==1 or len(l)==0:
            return -1
        l.sort()

        return l[-2]

        

        