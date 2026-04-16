class Task:
    def __init__(self, title, priority="low"):
        self.title = title
        self.status = "todo"
        self.priority = priority


class Board:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def move_task(self, title, status):
        for t in self.tasks:
            if t.title == title:
                t.status = status

    def filter(self, status):
        return [t.title for t in self.tasks if t.status == status]

    def high_priority(self):
        return [t.title for t in self.tasks if t.priority == "high"]


board = Board()

board.add_task(Task("Learn Python", "high"))
board.add_task(Task("Build project"))

board.move_task("Learn Python", "done")

print(board.filter("done"))
