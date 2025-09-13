# Define the same data
key1 = "Mark Mutai"
key2 = "Mark Mutai"
capacity = 10  # Size of our hypothetical internal array

print("Step 1: Show the keys are identical")
print(f"Key 1: '{key1}'")
print(f"Key 2: '{key2}'")
print(f"Are the keys equal? {key1 == key2}")
print()

print("Step 2: Generate Hash Codes (The 'Keys' for the hash table)")
hash_code_1 = hash(key1)
hash_code_2 = hash(key2)

print(f"Hash Code for key 1: {hash_code_1}")
print(f"Hash Code for key 2: {hash_code_2}")
print(f"Are the hash codes equal? {hash_code_1 == hash_code_2}")
print()

print("Step 3: Compress the huge hash code into a valid array index")
index_1 = hash_code_1 % capacity
index_2 = hash_code_2 % capacity

# Ensure the index is positive (though Python's % usually handles this)
index_1 = index_1 % capacity
index_2 = index_2 % capacity

print(f"Capacity of internal array: {capacity}")
print(f"Compressed Index for key 1: {hash_code_1} % {capacity} = {index_1}")
print(f"Compressed Index for key 2: {hash_code_2} % {capacity} = {index_2}")
print(f"Are the compressed indices equal? {index_1 == index_2}")
