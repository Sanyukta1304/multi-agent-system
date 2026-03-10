import ollama

class BaseAgent:

    def chat(self, system_prompt, user_prompt):

        response = ollama.chat(
            model="phi3",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
        )

        return response["message"]["content"]