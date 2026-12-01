'''Hash table class for shipment manager program'''
'''author Dom Clarke '''
'''version 1.0 '''
'''since 1.0 '''

''' 
* OS: Windows 11
* IDE: VSCode
* Copyright : This is my own original work 
* based on specifications issued by our instructor
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified, nor used generative AI as a final draft. 
* I have not given other fellow student(s) access to my program.
'''


#marker for empty after removal buckets
DELETED = object()


#Def hash table
class HashTable:
    def __init__(self, initial_capacity=11):
       
        self.table = [None] * initial_capacity
        self.size = 0


#ASCII-sum hash func 
    def hash_function(self, key):
        hash_code = 0

        for char in str(key):
            hash_code += ord(char)

        return hash_code % len(self.table)


#Linear probing
#insert method
    def insert(self, key, package):

        #Resize at 75% cap, +1 for inserted pkg
        if (self.size + 1) / len(self.table) > 0.75:
            self.resize()

        #Find starting bucket 
        index = self.hash_function(key)

        deleted_index = None

        #check buckets until empty found
        for i in range(len(self.table)):

            bucket_index = (index + i) % len(self.table)


            #remembers deleted index, continues search
            if self.table[bucket_index] is DELETED:
                if deleted_index is None:
                    deleted_index = bucket_index

                continue

            #insert in empty bucket
            if self.table[bucket_index] is None:

                if deleted_index is not None:
                    bucket_index = deleted_index

                self.table[bucket_index] = (key, package)
                self.size += 1
                return True

            # update pkg if id exists
            if self.table[bucket_index][0] == key:
                self.table[bucket_index] = (key, package)
                return True

        #fills deleted bucket if no never used are available
        if deleted_index is not None:
            self.table[deleted_index] = (key, package)
            self.size += 1
            return True

        #ret false if full
        return False


#get method
    def get(self, key):
        #starting bucket
        index = self.hash_function(key)

        #search w linear probing
        for i in range(len(self.table)):
            bucket_index = (index + i) % len(self.table)


            #return none on empty bucket
            if self.table[bucket_index] is None:
                return None

            #Skip empty after removes
            if self.table[bucket_index] is DELETED:
                continue


            #return on match
            if self.table[bucket_index][0] == key:
                return self.table[bucket_index][1]

        #return none if not found
        return None


#remove method
    def remove(self, key):
        #starting bucket
        index = self.hash_function(key)


        #Search w linear probing
        for i in range(len(self.table)):

            bucket_index = (index + i) % len(self.table)

            #Stop if bucket unused
            if self.table[bucket_index] is None:
                return False

            #Skip empty after removals
            if self.table[bucket_index] is DELETED:
                continue

            #Remove package if tracking ID matches
            if self.table[bucket_index][0] == key:
                self.table[bucket_index] = DELETED
                self.size -= 1
                return True
            

        #Ret False if not found
        return False


    #resize method. - load factor .75, double size
    def resize(self):
        #Save old table
        old_table = self.table

        #create new , double cap
        self.table = [None] * (len(old_table) * 2)
        self.size = 0

        #Fill resized table
        for bucket in old_table:

            if bucket is not None and bucket is not DELETED:

                self.insert(bucket[0], bucket[1])



