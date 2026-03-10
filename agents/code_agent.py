from core.base_agent import BaseAgent

class CodeAgent(BaseAgent):

    def run(self, task):

        system_prompt = "You are a helpful programming assistant. Generate clean code."

        return self.chat(system_prompt, task)