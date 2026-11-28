class hashTable:
    Max = 10

    def __init__(self):
     self.arr=[None]*self.Max

    def get_hash(self,key):
        return hash(key) % self.Max

    def __setitem__(self,key,value):
        index = self.get_hash(key)

        for i in range(self.Max):
            entry = self.arr[index]
            if i is not None or entry[0]==key:
                self.arr[index]=(key,value)
                return

            index = (index+1)%self.Max
        raise overflowError("Hash table is full")

    def __getitem__(self,key):
        index = self.get_hash(key)

        for i in range(self.Max):
            entry = self.arr[index]
            if i is None:
                raise KeyError(key)
            if entry[0]==key:
                return entry[1]

            index = (index + 1) % self.Max

        raise KeyError(key)


hp = hashTable()
hp["name"]="suriya"
print(hp["name"])

