name = input("请输入你的名字：")
task_count = int(input("请输入你今天完成的任务数量："))

tasks = []

for number in range(task_count):
    task = input("请输入第 " + str(number + 1) + " 项任务：")
    tasks.append(task)

def show_tasks(tasks):
    print("你今天完成的任务是：")

    if len(tasks) == 0:
        print("今天没有记录任务。")
    else:
        for number in range(len(tasks)):
            print(str(number + 1) + ". " + tasks[number])

def create_tomorrow_plan(tasks):
    tomorrow_tasks = []

    for task in tasks:
        tomorrow_tasks.append("复习：" + task)

    tomorrow_tasks.append("学习新的 Python 知识")

    return tomorrow_tasks

def show_tomorrow_plan(tasks):
    print("\n=== 明天的计划 ===")

    for number in range(len(tasks)):
        print(str(number + 1) + ". " + tasks[number])

print("你好，" + name)
show_tasks(tasks)

tomorrow_plan = create_tomorrow_plan(tasks)
show_tomorrow_plan(tomorrow_plan)