import json
from logging import log
tasks = []

while True:
    print("1. اضافة مهمة جديدة")
    print("2. عرض المهام")
    print("3. تحديد المهمة كمكتملة")
    print("4. الخروج")
    choice = input("اختار رقم: ")
    if choice == "1":
        task = input("اكتب المهمة: ")
        tasks.append(task)
    elif choice == "2":
        print("المهام اللي عندك:")
        for i , task in enumerate(tasks):
            print(f"{i}. {task}")
    elif choice == "3":
        index = int(input("اكتب رقم المهمة : "))
        if 0 <= index < len(tasks):
            tasks[index] = tasks[index] + " (✅)"
        else:
            print("رقم المهمة مش صحيح")
    elif choice == "4":
        print("مع السلامة 👋")
        with open("tasks.json", "w") as f:
         json.dump(tasks, f)
        break
    else:
        print("اختيار غير صحيح")