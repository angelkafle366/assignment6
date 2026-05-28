# 1. Even or Odd from 1 to 5

for i in range(1,6):
    if i % 2 == 0:
        print("Number", i, "is even.")
    else:
        print("Number", i, "is odd.")


# 2. Sum of list elements

lst = [10,20,30,40]
total = 0

for i in lst:
    total = total + i
    print("Added", i, ". Running total is", total)

print("------------------------------")
print("Total Sum:", total)


# 3. Student greetings

student_names = ["Ram", "Hari", "Sita"]

print("--- Email Greetings Generated ---")

for name in student_names:
    print("Hi", name + ", your course approval is ready!")


# 4. Book chapter summary

pages = [45,30,50,40]

print("--- Book Chapter Summary ---")

count = 1

for i in pages:
    print("Chapter", count, "has", i, "pages.")
    count = count + 1


# 5. Product of list elements

lst = [4,5,3,2]

product = 1

for i in lst:
    product = product * i

print(product)


# 6. Multiplication table of 11

number = 11

for i in range(1,11):
    print(number, "x", i, "=", number*i)


# 7. Reverse a list

lst = [3,2,1,4,5]

new_list = []

for i in lst:
    new_list.insert(0,i)

print(new_list)


# 8. Common elements in two lists

a = [1,2,3,4,5]
b = [3,4,5,6,7]

for i in a:
    if i in b:
        print(i)


# 9. Print 1 and 4 only

lst = [1,2,3,4]

for i in lst:
    if i == 1 or i == 4:
        print(i)


# 10. Remove vowels from string

text = "education"

vowels = "aeiou"
new_text = ""

for i in text:
    if i not in vowels:
        new_text = new_text + i

print(new_text)


# 11. Count vowels and consonants

text = "Loops are Fun"

vowels = 0
consonants = 0

for i in text.lower():
    if i.isalpha():
        if i in "aeiou":
            vowels = vowels + 1
        else:
            consonants = consonants + 1

print("vowels:", vowels)
print("consonants:", consonants)


# 12. Separate odd and even numbers

lst = [1,2,3,4,5]

odd = []
even = []

for i in lst:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

print("Odd:", odd)
print("Even:", even)


# 13. Prime number

num = 7

count = 0

for i in range(1,num+1):
    if num % i == 0:
        count = count + 1

if count == 2:
    print("Prime Number")
else:
    print("Not Prime Number")


# 14. Separate datatypes

lst = [1,2,3,4,"a","b"]

numbers = []
strings = []

for i in lst:
    if type(i) == int:
        numbers.append(i)
    else:
        strings.append(i)

print(numbers)
print(strings)


# 15. Count digits and letters

text = "Python123"

letters = 0
digits = 0

for i in text:
    if i.isalpha():
        letters = letters + 1
    elif i.isdigit():
        digits = digits + 1

print("Letters:", letters)
print("Digits:", digits)


# 16. Username and password validation

username = "admin"
password = "1234"

if username == "admin" and password == "1234":
    print("Valid")
else:
    print("Invalid")


# 17. Odd or Even

num = 10

if num % 2 == 0:
    print("Even")
else:
    print("Odd")


# 18. Factorial

num = 5

fact = 1

for i in range(1,num+1):
    fact = fact * i

print(fact)


# 19. Multiplication table from 1 to 8

for i in range(1,9):
    print("Table of", i)

    for j in range(1,11):
        print(i, "x", j, "=", i*j)

    print()


# 20. Print 1 and 2 only

lst = [1,2,3,4]

for i in lst:
    if i == 1 or i == 2:
        print(i)


# 21. Sum of odd numbers

total = 0

for i in range(1,101):
    if i % 2 != 0:
        total = total + i

print(total)


# 22. Sum of even numbers

total = 0

for i in range(1,101):
    if i % 2 == 0:
        total = total + i

print(total)


# 23. Count spaces in string

text = "Python is fun"

count = 0

for i in text:
    if i == " ":
        count = count + 1

print(count)


# 24. Cube of list elements

lst = [1,2,3,4]

new_list = []

for i in lst:
    new_list.append(i**3)

print(new_list)


# 25. Reverse a string

a = "programming"

rev = ""

for i in a:
    rev = i + rev

print(rev)


# 26. Print 0 to 7 only using break

for i in range(50):
    if i == 8:
        break

    print(i)


# 27. Print every letter

text = "Python"

for i in text:
    print(i)


# 28. Print Hello with names only

a = ["ram","shyam",1,2]

for i in a:
    if type(i) == str:
        print("Hello!", i)


# 29. Append Dr. prefix

a = ["ram","shyam",1,2]

new_list = []

for i in a:
    new_list.append("Dr." + str(i))

print(new_list)


# 30. Append square of each number

lst = [1,2,3,4]

new_list = []

for i in lst:
    new_list.append(i*i)

print(new_list)


# 31. Append positive numbers only

lst1 = [111, 32, -9, -45, -17, 9, 85, -10]

new_list = []

for i in lst1:
    if i > 0:
        new_list.append(i)

print(new_list)


# 32. Print 0 to 6 except 3 and 6

lst = [0,1,2,3,4,5,6]

for i in lst:
    if i == 3 or i == 6:
        continue

    print(i)


# 33. Append datatype of each element

lst1 = [1,"a",2.5,True]

lst2 = []

for i in lst1:
    lst2.append(type(i))

print(lst2)


# 34. Use else block with for loop

for i in range(5):
    print(i)
else:
    print("Done")


# 35. Print series 105 98 -------7

for i in range(105,6,-7):
    print(i)


# 36. Remove bad characters

bad_chars = [';', ':', '!', "*"]
string = "py;th* o:n ! ;py * t*h:o !n"

new_string = ""

for i in string:
    if i not in bad_chars and i != " ":
        new_string = new_string + i

print(new_string)


# 37. Count even and odd numbers

numbers = [1,2,3,4,5,6,7,8]

even = 0
odd = 0

for i in numbers:
    if i % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1

print("Even:", even)
print("Odd:", odd)


# 38. Sum of multiples of 3 or 5

total = 0

for i in range(3,100):
    if i % 3 == 0 or i % 5 == 0:
        total = total + i

print(total)


# 39. Sum of even and odd separately

even_sum = 0
odd_sum = 0

for i in range(1,101):
    if i % 2 == 0:
        even_sum = even_sum + i
    else:
        odd_sum = odd_sum + i

print("Even Sum:", even_sum)
print("Odd Sum:", odd_sum)


# 40. Count occurrence of specific number

lst = [1,2,3,2,4,2,5]
search = 2

count = 0

for i in lst:
    if i == search:
        count = count + 1

print(count)