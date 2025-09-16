fruits = ["apple", "banana", "mango","papaya","Guava","Ramphal"]

for fruit in fruits:
    print("I like", fruit)

# Empty list to store names
candidates = []

# Input loop
for i in range(5):
    name = input(f"Enter candidate {i+1} name: ")
    candidates.append(name)   # store in list

# Print later using another loop
print("\nCandidate List:")
for i in range(len(candidates)):
    print(f"Candidate {i+1}: {candidates[i]}")

sumnum = 0
for i in range(1,101):
    sumnum += i 
    
print(sumnum)      


total = 0
count = 1 
while count <= 100:
    total += count 
    count += 1   # increase count by 1

print("Sum of numbers from 1 to 100 is:", total)

total = 0
count = 1 
while count <= 100:
    if count%2==0 :
        total += count 
    count += 1   # increase count by 1

print("Sum of even numbers from 1 to 100 is:", total)


total = 0

for i in range(1, 101):
    if i % 2 == 0:   # check even
        total += i

print("Sum of even numbers from 1 to 100 is:", total)

https://www.youtube.com/watch?v=vwj89i2FmG0