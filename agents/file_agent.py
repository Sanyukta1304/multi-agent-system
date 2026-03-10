class FileAgent:

    def run(self, task):

        if "create file" in task.lower():

            filename = task.split("called")[-1].strip()

            with open(filename, "w") as f:
                f.write("")

            return f"{filename} created."

        return "File task not recognized."