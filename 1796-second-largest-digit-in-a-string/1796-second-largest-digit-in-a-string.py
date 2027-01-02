class Solution:
    def secondHighest(self, s: str) -> int:
      
        largest=-1
        second=-1

        for i in s:
            if i.isdigit():
                d=int(i)

                if d>largest:
                    second=largest
                    largest=d
                elif d<largest and d>second:
                    second=d
        return second

        