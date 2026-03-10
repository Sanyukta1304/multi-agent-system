import requests

class ApiAgent:

    def run(self, task):

        if "quote" in task.lower():

            url = "https://zenquotes.io/api/random"

            try:
                response = requests.get(url)
                data = response.json()
                return data[0]["q"] + " - " + data[0]["a"]

            except:
                return "Could not fetch quote. Check internet connection."

        return "API task not recognized."