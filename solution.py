#  Q1
for i in range(1, 51):
    if i % 3 == 0 and i % 5 == 0:
        print('FizzBuzz')
    elif i % 3 == 0:
        print('Fizz')
    elif i % 5 == 0:
        print('Buzz')
    else:
        print(i)

# Q2
def leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return True
    else:
        return False

# Q3
L1 = [5,4,3,2,1]
L2 = [5,4,3,2,1]

print(L1 == L2)
print(L1 is L2)

# Q4
a = 5
b = 10

a = a ^ b
b = a ^ b
a = a ^ b
print(a, b)

# Q5
count = 0
num = 2

while count < 10:
  
    for i in range(2, num):
        if num % i == 0:
            break
else:
        print(num)
        count += 1
    num += 1

# Q6
for i in range(1, 21):
    if i == 18:
        break
    if i == 13:
        continue
    if i % 4 == 0:
        pass 
    
    print(i)

# Q7
def letter_grade(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    else:
        return 'Fail'

# Q8
num = 9876
rev = 0

while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10
print(num)
print(rev)

# Q9
scores = [55, 70, 85, 60, 85]

highest = max(scores)
scores.remove(highest)

second = max(scores)
print(second)

# Q10
unique = list(set([10, 20, 20, 30, 40, 40, 50]))
print(unique)

# Q11
intersection = list(set(L1) & set(L2))
print("Common elements:", intersection)

# Q12
subjects = ("Maths", "Physics", "Chemistry")

try:
    subjects[2] = "Biology"

except TypeError as e:
    print("Error while modifying tuple:", e)

# Q13
from collections import Counter

text = "frequencyes"

freq = Counter(text)

print(freq)

# Q14
squares = []
for i in range(2, 21, 2):
    squares.append(i*i)

print(squares)

# Q15
d = {'a':1, 'b':2, 'c':3, 'd':4}

new_dict = {}
for k in d:
    if d[k] > 2:
        new_dict[k] = d[k]

print(new_dict)
