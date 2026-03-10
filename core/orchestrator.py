from agents.file_agent import FileAgent
from agents.api_agent import ApiAgent
from agents.web_agent import WebAgent
from agents.code_agent import CodeAgent


class Orchestrator:

    def __init__(self):
        self.file = FileAgent()
        self.api = ApiAgent()
        self.web = WebAgent()
        self.code = CodeAgent()

    def run(self, task):

        task = task.lower()

        if "file" in task or "create" in task:
            return self.file.run(task)

        elif "quote" in task:
            return self.api.run(task)

        elif "search" in task:
            return self.web.run(task)

        elif "code" in task or "python" in task:
            return self.code.run(task)

        else:
            return "Task not recognized."