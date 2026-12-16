class TimeMap:

    def __init__(self):
        self.d = {}
        
    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.d:
            self.d[key] = []
        self.d[key].append((value,timestamp))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.d:
            return ""
        else:
            keys = self.d[key]
            '''
            [("happy",1),("sad",3),("happy",6)]

            get("alice", 4)

            To find the greatest timestamp less than or equal to self.timestamp

            '''
            l , r = 0,len(keys)-1
            while l < r:
                mid = l + (r-l+1)//2
                # upper mid gets updated

                if timestamp == keys[mid][1]:
                    return keys[mid][0]
                elif timestamp > keys[mid][1]:
                    l = mid
                else: # timestamp < keys[mid][1]
                    r = mid-1
            if timestamp >= keys[l][1]:
                return keys[l][0]
            else:
                return ""

            

        
