# 1. to write a sentence into two different line
str1 = "Hello,\nthis is python course"
print(str1)
# o/p:
# Hello,
# this is python course


# 2. to give a tab space between two words
str2 = "Hello \tWorld!"
print(str2)
# o/p:
# Hello   World!

# ----------------------------------------------------------------------------------------
"""
NOTES:
Strings: String is data type that stores a sequence of characters.

Basic Operations:
(i) concatenation
    "hello" + "world" => "helloworld"
(ii) length of str
    len(str)

    
Indexing:
str = A p n a _ C o l l e g e
      0 1 2 3 4 5 6 7 8 9 10 11

print(str[3])    //a
print(str[8])    //l

str[1] = b   //Not Valid (assignment of value in string is not allowed)

Slicing:
Accessing parts of a string
    str[starting_idx : ending_idx]  //ending idx is not included
    str = "HelloWorld"
    str[1:4] is "ell"
    str[ :4] is same as str[0:4]
    str[1: ] is same as str[1:len(str)]

Imp: in python, we have Negative Index
 A  p  p  l  e
-5 -4 -3 -2 -1

str = Apple
str[-3 : -1] is "pl"

"""
str3 = "Hello World"
print(str3[1:4]) #o/p: ell
print(str3[6:len(str3)]) #o/p: World
print(str3[1: -2])   #o/p: ello Wor

#--------------------------------------------------------------------------------


#String Functions:

str4 = "i am a coder."

#1. str4.endswith("er.") #returns true if string ends with substr
print(str4.endswith("er."))


#2. str4.capitalize()  #capitalizes 1st char
print(str4.capitalize())
#it will not change the original string. it will create a new string and will make first letter capital
#so, when we again run:  print(str4)  it will give me "i am coder" not "I am coder"
#we can store the new string and use it later. example: newStr = str4.capitalize()
#but if we want our str4 should change; we can simply write str4 = str4.capitalize()


#3. str.replace(old, new) #replaces all occurrences of old with new
str5 = "Hi, My name is Walter Hartwell White"
print(str5.replace("e", "x"))   #o/p: Hi, My namx is Waltxr Hartwxll Whitx
print(str5.replace("Walter Hartwell White", "Heisenberg"))    #o/p: Hi, My name is Heisenberg


#5. str.find(word) #returns 1st index of 1st occurrences
print(str5.find("e"))  #o/p: 10
print(str5.find("z"))  #o/p: -1 (not present)
print(str5.find("te"))  #o/p: 18 

#6. str.count("am") #counts the occurrence of substr in string 
print(str5.count("te")) #o/p: 2
print(str5.count("H")) #o/p: 2

#----------------------------------------------------------------------------------
#Practice Questions

#Q.1. WAP to input user's first name & print its length.
firstName = input("Enter first name: ")
print("Hello, "+firstName +", Length of your name is "+ str(len(firstName)))

#Q.2. WAP to find the occurrence of '$' in a String.
str6 = "h$llo hi by$"
print(str6.count('$'))   #o/p: 2

#----------------------------------------------------------------------------------
"""
Conditional Statements:

    if-elif-else (SYNTAX)

    if(condition) :
        statement1
    elif(condition) :
        statement2
    else:
        statementN

Note: 
if statement always runs.
elif can run as many times based on condition
else run only once

ex: i want to print a number if greter than 3 and 4 or not.
num = 5
if(num>4):
    print(num + " is greater than 4")
if(num>3):
    print(num + " is greater than 3")

o/p: 
5 is greater than 4
5 is greater than 3

"""
light="green"

if(light=="red"):
    print("stop")   # we need to give 4space/tab. else it will be syntax error.
                    # this way of giving spaces is know as indentation. if is very important in python
                    # as we don't use curly braces like javascript in here.
elif(light=="green"):
    print("yeahhhh")
    print("go")
elif(light=="yello"):
    print("look")
print("end of code")

#o/p: 
"""
yeahhhh
go
end of code

"""
#Grade students based on marks. marks>=90,grade="A". 90>marks>=80,grade="B". 80>marks>=70,grade="C".70>marks,grade="D"


marks = int(input("Enter marks of the student: "))

if(marks>=90):
    grade = "A"
elif(marks>=80 and marks<90):
    grade = "B"
elif(marks>=70 and marks<80):
    grade= "C"
else:
    grade="D"

print("grade of the student is ", grade)


# nesting : statement inside another statement
age = 81
if(age>=18):
    if(age>=80):
        print("can't drive")
    else:
        print("can drive")
else:
    print("cannot drive")


#-------------------------------------------------------------------------------------------------
#Practice Questions
#Q.1. WAP to check if a number entered by the user is odd or even.
num = int(input("Enter the number: "))
if(num%2==0):
    print("even")
else:
    print("odd")
#Q.2. WAP to find greatest of 3 numbers entered by the user.
num1 = int(input("Enter the 1st number: "))
num2 = int(input("Enter the 2nd number: "))
num3 = int(input("Enter the 3rd number: "))

if(num1>num2 and num1>num3):
    print(num1, "is greatest")
elif(num2>num3):
    print(num2, "is greatest")
else:
    print(num3, "is greatest")

#Q.3. WAP to check if a number is a multiple of 7 or not.
num = int(input("Enter the number: "))
if(num%7==0):
    print(True)
else:
    print(False)