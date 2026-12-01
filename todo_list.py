tasks = []

print("To-Do List App")

while True:
  print("\n1. Add Task")
  print("2. view Tasks")
  print("3. Delete Task")
  print("4. Exist")

choice = input("Enter your choice: ")

if choice == "1":
  task = input("Enter your task:")
  tasks.append(task)
  print("Task added successfully!")

elif choice == "2":
  print("\nYour Tasks:")
  for i in range(len(tasks)):
    print(i +1, ".", tasks[i])

elif choice == "3":
  number = int(input("Enter task number to delete: "))
  tasks.pop(number - 1)
  print("Task deleted successfully!")

elif choice == "4":
  print("Goodbye!")
  break
else:
  print("Invalid choice, try again!")
