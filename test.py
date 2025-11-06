import requests

print("🎭 Random Joke Generator 🎭")
print("--------------------------------")

while True:
    
    # Fetch a random joke from the API
    response = requests.get("https://official-joke-api.appspot.com/random_joke")
    if response.status_code == 200:
        data = response.json()
        print(f"\n😂 {data['setup']}")
        print(f"👉 {data['punchline']}")
    else:
        print("\n⚠️ Couldn't fetch a joke right now. Try again later.")

    again = input("\nDo you want another joke? (yes/no): ").strip().lower()
    if again != 'yes':
        print("\nThanks for laughing! 😄")
        break
