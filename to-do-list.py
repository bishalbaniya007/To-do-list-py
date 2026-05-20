def add_task(tasks):
  print("\n--- Add Task ---")

  task = input("\nEnter the task you want to add: ").strip()

  if task not in tasks:
    tasks.append(task)
    print(f"Task added successfully to the list")
  
  else:
    print("Task already exists.")


def remove_task(tasks):
  print("\n--- Remove Task ---")

  task = input("\nEnter the task you want to remove: ").strip()

  if task not in tasks:
    print("Invalid task! Task not found in list.")
  
  else:
    tasks.remove(task)
    print(f"Task removed successfully from the list.")
  

def view_task(tasks):
  print("\n--- View Tasks ---")

  if not tasks:
    print("The list is empty")
    return

  for task in tasks:
    print(task)


def main():
  tasks = []    # empty list to store the tasks

  while True:
    print("\n--- TO DO LIST ---")
    print("1. Add task")
    print("2. Remove task")
    print("3. View tasks")
    print("4. Exit")
    
    try:
      choice = int(input("\nEnter your choice: "))
      if(choice == 1):
        add_task(tasks)
      
      elif (choice == 2):
        remove_task(tasks)

      elif(choice == 3):
        view_task(tasks)
      
      elif(choice == 4):
        print("--- Thank you for trying this ---")
        break

      else:
        print("Invalid choice! Choose between 1 and 4.")
    
    except ValueError:
      print("Invalid input!!!")



if __name__ == "__main__":
  main()
