from datetime import datetime

class AbstractLogger:
    def log(self, message):
        pass

class ConsoleLogger(AbstractLogger):
    def log(self, message):
        print(message)

class FileLogger(AbstractLogger):
    def log(self, message):
        now = datetime.now()
        current_time = now.strftime("%H:%M:%S")
        with open('2025-03-30.log', 'a') as file:
            file.write(current_time + ' ' + message + '\n')

class Calculator:
    def __init__(self, loggers):
        self.loggers = loggers

    def move(self, a, b):
        for logger in self.loggers:
            logger.log('try to add ' + str(a) + ' and ' + str(b))
        return a + b

console_logger = ConsoleLogger()
file_logger = FileLogger()
inst = Calculator([file_logger, console_logger])

inst.move(90, 12)