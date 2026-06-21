# 1.Создайте файл users.py
# 2. Создайте там переменную users значением которого будет массив обьектов(список словарей),
# каждый обьект будет иметь ключи firstName, lastName, age, hobby, job
# 3. Добавьте 5 обьектов пользователей
users = [
{
"firstName": "Ali",
"lastName": "Karimov",
"age": 25,
"hobby": "football",
"job": "driver"
},
{
"firstName": "Bek",
"lastName": "Tashmatov",
"age": 30,
"hobby": "reading",
"job": "teacher"
},
{
"firstName": "Sara",
"lastName": "Ahmedova",
"age": 22,
"hobby": "music",
"job": "student"
},
{
"firstName": "Umar",
"lastName": "Ismoilov",
"age": 28,
"hobby": "boxing",
"job": "programmer"
},
{
"firstName": "Madinа",
"lastName": "Saidova",
"age": 26,
"hobby": "cooking",
"job": "designer"
}
]
for user in users:
    print(user)
   # это для sourcetree