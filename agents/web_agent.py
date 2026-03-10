import webbrowser

class WebAgent:

    def run(self, task):

        query = task.replace("search", "").strip()

        if query == "":
            return "Please type something to search."

        url = f"https://www.google.com/search?q={query}"

        webbrowser.open(url)

        return f"Opening search for: {query}"