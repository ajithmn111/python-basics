from email.iterators import typed_subpart_iterator

1.Answer any one of the following(5 marks)
a.What is the use of map(),filter() and reduce()
Function?Explain with example?(5 marks)
b.What are major datatypes in Python? Explain with example (5 marks)
c). What are 5 key features of Python Language?
1)easy to learn-python syntax is same compared to other programmingg language.it is easy for beginners to understand
example:print('hello world')

2)dynamically typed: we dont need to declare the type of variables
example:
x=10
x="python"
print(x)

3)interpreted language:python executes code line by line.which makes testing easier
example:
print('line 1')
print('line 2')

4)object oriented:we can create our own object with classes

5)high level  language:python is a high level programming language
example:
a=5
b=5
sum=(a+b)
print(sum)



2. Answer any one of the following (2 marks)
a).
What is Lambda Function?.Where it is used?(2 marks)
b.What do you mean by comprehension?
What are the different types of comprehension?Explain?(2 marks)
COMPREHENSION:
comprehension is easy way to create a list,set,dictionaries using a single line code

TYPES OF COMPREHENSION:
.)list
.)set
.)dictionaries

LIST:
list comprehension is uesd to create a list using a single code
 [0, 1, 4, 9, 16]
new = [i * i for i in range(5)]
print(new)

SET:
set comprehension is used to create a set using a single code
s="hello world"
# new={i for i in s}

DICTIONARIES:
dictionary comprehension is used to create a dictionaries using a single code
 l=[1,2,3,4]     #to find sruare
# new={i:i**2 for i in l}
# print(new)
c.What do you mean by Modules and Packages?
What is the use of import statement?(2 marks)





3). Answer any one of the following (3marks)()
a)Given a list of words, create a string made of the first letter of each word.
Input: ["Python", "Is", "Great"] → Output: "PIG"




b).From a string containing mixed characters, create a new string containing only digits.
Input: "abc123x7z" → Output: "1237"

c).Find the Largest Digit
Given a number, find the largest digit using a while loop.
Example: n = 4592 → Output: 9

4). Write a python program that takes a sentence and returns a dictionary (5 marks)
Keys are words in the sentence.
Values are dictionaries with:
“length”->Length of the word
“is_palindrome”->True if the word is palindrome,otherwise False.
“count” ->number of occurences of the word
Sample Input:
Sentence=”madam and racecar are level racecar madam”
Sample Output:
{“madam”:{‘length’:5,’is_palindrome”:True,’count’:2},
“and”:{‘length’:3,’is_palindrome”:False,’count’:1},
“racecar”:{‘length’:7,’is_palindrome”:True,’count’:2},
“are”:{‘length’:3,’is_palindrome”:False,’count’:1},
“level”:{‘length’:5,’is_palindrome”:True,’count’:1}
}
S = input("Enter a sentence: ")
words = S.split()
results = {}
for word in words:
    if word not in results:
        results[word] = {
            'length': len(word),
            'is_palindrome': word == word[::-1],
            'count': 1
        }
    else:
        results[word]['count'] += 1
print(results)
5). Answer any one of the following
Print the Pattern(5 marks)
a)
1 0 0 0 0
0 2 0 0 0
0 0 3 0 0
0 0 0 4 0
0 0 0 0 5



for i in range(1,6):
    for j in range(1,6):
        if(i==j):
            print(i,end=" ")
        else:
            print(0,end=" ")
    print()


b)
5 4 3 2 1
4 3 2 1
3 2 1
2 1
1
                                                     (20 marks)
