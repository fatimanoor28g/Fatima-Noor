print("hello python")
print(2+3)
print(12+8)
print(10*4)
# This is a comment
print("hello")
marks=85
print(marks)
age = 20
if age >= 18:
    print("Adult")
is_raining = True
if is_raining:
    print("take an umbrella")
    print("wear shose")
name ="fatima"
Name ="asma"
print(name)
print(Name)
price = 200
quantity= 3
total=price*quantity
print(total)
student_name="fatima"
marks_1= 80
total_marks=100
print(student_name,marks_1,total_marks)
name,age,city = "fatima" , 22 ,"lahore"
print(name)
print(age)
print(city)
x=3
y=9
x,y=y,x
print(x,y)
a=3
b=4
c=5
print(a,b,c)
students=30
absent=4
present=students-absent
print(present)
price=23.4
temperature=37.3
print(price,temperature)
weight=74
height=5.8
print(weight*height)
name ="fatima"
city= "lahore" 
print(name)
print(city)
code =(1234)
print(code)
print(type(code))
in_logged_in=True
is_admin=False
print(in_logged_in)
print(is_admin)
age=20
print(age>=18)
print(age<18)
phone=None
print(phone)
phone="03019648474"
print(phone)
age=20
weight=74
height=5.8
active=True
print(type(age))
print(type(weight))
print(type(height))
print(type(active))
name=input("enter your name:")
print("hello","fatima")
city=input("your city:")
print("you live in" ,"lahore")
age=int(int(22))
print(age+1)
a=20
b=10
print(int(a)+int(b))
name="fatima"
age=22
print(f"my name is{name} and my age is {age}")
price=105.6
print(f"price=Rs.{price}")
a = 10
b = 3
print(a + b) # addition
print(a - b) # subtraction
print(a * b) # multiplication
print(a / b) # division
print(a // b) # floor division
print(a % b) # remainder
print(a ** b) # power
minutes = 135
hours = minutes // 60
remaining = minutes % 60
print(hours, remaining)
score = 10
score += 5
print(score)
x = 20
x -= 4
print(x)
x *= 2
print(x)
x /= 4
print(x)
x = 20
x -= 4
print(x)
x *= 2
print(x)
x /= 4
print(x)
a=10
b=7
print(a==b)
print(a!=b)
print(a>b)
print(a<b)
print(a>=10)
print(b<=7)
saved_password="python1234"
entered="python1234"
print(entered==saved_password)
age=22
has_id= True
print(age>=21 and has_id)
marks=80
attandance=75
print(marks>=75 and attandance>=70)
result=None
print(result is None)
print(result is not None)
first_name='fatima'
message= 'python is easy to start'
print(name)
print(message)
text= 'hi fatima'
print(len(text))
word='fatima'
print(word[2])
print(word[1])
print(word[5])
text="python"
print(text[0:4])
print(text[:3])
name="FaTiMa nOoR"
print(name.lower())
print(name. upper())
print(name.title())
text="banana"
print(text.count("n"))
sentence="Red Green Black"
colour=sentence.split()
print(colour)
text="fatima","is","a","girl"
sentence="".join(text)
print(sentence)
print("Name:\tFatima\nAge:\t22")
message="""Fatima
is
girl"""
print(message)
first="fatima"
last="noor"
username=(first[1]+last).lower()
print(username)
email = "student@example.com"
print("@" in email and "." in email)

fruits=("apple","banana","orange")
print(fruits)
student = ["Ali", 20, 85.5, True]
print(student)
colours=["black","white","mehroon"]
colours[2]="offwhite"
print(colours)
number=[1,2,3,4]
number[1:2]=[5,6]
print(number)
task=["study","practice"]
task.append("quize")
print(task)
a=[1,2]
b=[5,6]
a.extend(b)
print(a)
fruits=["apple","banana","kiwi"]
fruits.remove("banana")
print(fruits)
items=[1,2,3,4]
items.clear()
print(items)
numbers=[1,2,3,4,5]
print(numbers[1:3])
print(numbers[::2])
print(numbers[::-2])
name="fatima","aqsa","isbah"
print(len(name))
numbers = [1,2,3,4]
numbers.sort()
print(numbers)
items="pencil","pen","bag","books","pen","colour"
print(items.index("bag"))
print(items.count("pen"))
a=[1,2,3]
b=a.copy()
b.append(4)
print(a)
print(b)
a=[1,2]
b=a
b.append(4)
print(a)
print(b)
points=(20,30)
print(points)
print(points[0])
values = (1, 2, 2, 3)
print(values.count(2))
print(values.index(3))
number={1,2,3,4,5,6,6,6,7,8,9,10,10,10}
print(number)
name={"fatima","aqsa","isbah","Ali","fatima"}
unique_name=set(name)
print(unique_name)
students={
    "name":"fatima",
    "age":"22",
    "city":"lahore"
}
print(students)
student={"name":"fatima","age":"22"}
removed_age=student.pop("age")
print(removed_age)
print(student)
student = {"name": "Ali", "marks": 90}
print(student.keys())
print(student.values())
student={"name":"fatima"}
print(student.get("phone"))
print(student.get("phone","not avaible"))
matrix=[1,2],[3,4]
print(matrix[0])
print(matrix[0][1])
student=[
    {"name":"fatima","age": "22"},
    {"name":"asma","age":"22"}
    ]
print(student[1]["name"])
age=22
if age>=18:
    print("you are an adult")
role="admin"
if role=="admin":
    print("open admin pannel")
number=11
if number%2==0:
   print("even")
else:
     print("odd")
password="python1234"
if password=="python1234":
    print("password is correct")
else:
    print("password is wrong")
marks=81
if marks>=90:
    print("Grade A+")
elif marks>=80:
    print("Grade A" )
elif marks>=70:
    print("Grade B")
else:
    print("need improvement")
a = 10
b = 5
operator = "*"
if operator == "+":
    print(a + b)
elif operator == "-":
    print(a - b)
elif operator == "*":
    print(a * b)
elif operator == "/":
    print(a / b)
else:
    print("Unknown operator")
    