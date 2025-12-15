

def show_menu():
    print("Menu Choose option:")
    print("1) Show tasks")
    print("2) Add task")
    print("3) Mark as done")
    print("4) Show specific task")
    print("5) Delete task")
    print("6) Exit")


def show_tasks(tasks):
    print("\n Here are tasks: \n")
    for task in tasks:
        print(f"\n {task['info']}: {task['description']} \nIs done {task['done']} \n")


def add_task(tasks):
    inpt=input().strip()
    inf, des = inpt.split(",")
    task = {'info': inf, 'description': des, 'done': False}
    tasks.append(task)
    print(f"task: {task['info']} added \n")


def mark_as_done(tasks):
    num=(int(input("input number\n"))-1)
    tasks[num]["done"] = True
    print(f"task: {tasks[num]['info']} marked as done \n")

def delete_task(tasks):
    num=(int(input("input number\n"))-1)
    y=tasks[num]['info']
    x=tasks.pop(num)
    print(f"Deleted task: {y}\n")
        


def show_task(tasks):
    num=(int(input("input number\n"))-1)
    print(f"task: {tasks[num]['info']}: {tasks[num]['description']}, \nIs done {tasks[num]['done']}  \n")


def main():
    with open("tasks.txt","r") as f:
        task = []
        for line in f:
            line = line.strip()   
            if line == "":
                continue
            else:
                inf, desc, done  = line.split(",")
                ontask = {"info": inf.strip(), "description": desc, "done": done}
                task.append(ontask)
        
    while (True):
        show_menu()
        choose = int(input())
        if choose == 1:
            show_tasks(task)
        elif choose == 2:
            add_task(task)
            with open("tasks.txt","w") as f:
                for i in range(len(task)):
                    f.write(f"{task[i]['info']},{task[i]['description']},{task[i]['done']}\n")
        elif choose == 3:
            mark_as_done(task)
            with open("tasks.txt","w") as f:
                for i in range(len(task)):
                    f.write(f"{task[i]['info']},{task[i]['description']},{task[i]['done']}\n")
        
        elif choose == 4:
            show_task(task)
        elif choose == 5:
            delete_task(task)
            with open("tasks.txt","w") as f:
                for i in range(len(task)):
                    f.write(f"{task[i]['info']},{task[i]['description']},{task[i]['done']}\n")

        elif choose == 6:
            print("Goodbye")
            break
        else:
            print("Choose valid answer")
        

if __name__ == "__main__":
    main()