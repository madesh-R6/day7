tasks=[]
while True:
    print("\n 1.add tasks")
    print("2.view tasks")
    print("3.remove tasks")
    print("4.exit")
    choice=input("enter a choice:")
    if choice=="1":
        task=input("enter the task:")
        tasks.append(task)
        print("task added")
    elif choice=="2":
        print("\n your task")
        for i ,t in enumerate(tasks):
            print(f"{i+1}.{t}")
    elif choice=="3":
        num=int(input("enter task number to remove:"))
        tasks.pop(num-1)
        print("task removed")
    elif choice=="4":
        break
    else:
        print("invalid choice")
