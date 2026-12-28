import webbrowser
import urllib.parse


def view_history(search_history):
    if not search_history:
        return "No search history yet..."
    
    history=""
    for idx, search in enumerate(search_history):
        if idx !=4:
            history+=f"Search {idx+1} {search}\n"
        else:
            break
    print(history)

def use_internet():
    past_results=[]
    
    def search_web():
        query=input("Enter a search query: ")
        if not query:
            print("Invalid query")
            return None
        encoded_query = urllib.parse.quote_plus(query)
        url= f"https://google.com/search?q={encoded_query}"
        success=webbrowser.open_new(url)
        past_results.append(query)
        return success
    
    
    while True:
        print(
            """
            Search Options:
            1. Search Google
            2. View Search History
            3. Back To Home
            """
        )
            
        option=input("Select an option 1-3")
        option=int(option)
        if option == 1:
            search_web()
        elif option == 2:
            view_history(past_results)
        elif option == 3:
            print("HAVE A NICE DAY!")
            #home function goes here
            break
        else:
            print("ENTER A VALID INPUT!")

if __name__ == "__main__":
    use_internet()

