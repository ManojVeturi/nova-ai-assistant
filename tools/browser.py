import webbrowser

def google(query):
    webbrowser.open(
        f"https://www.google.com/search?q={query}"
    )

def youtube(query):
    webbrowser.open(
        f"https://www.youtube.com/results?search_query={query}"
    )
