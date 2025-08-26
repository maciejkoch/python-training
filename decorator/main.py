class Printer:
    def __init__(self):
        self.executions = []

    def info(self, text):
        def decorator(func):
            self.executions.append(func)
            print(text)
            return func
        return decorator
 
    def print_executions(self):
        for execution in self.executions:
            execution()


printer = Printer()


@printer.info("I am a decorator")
def hello():
    print("Hello, world!")


@printer.info("I am a decorator")
def hello2():
    print("Hello, world 2!")


printer.print_executions()