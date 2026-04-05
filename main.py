# Social Media Decision Making Application

import random   # Module used

# List of content types
content_types = ["news", "meme", "educational", "personal", "controversial"]

# Function to get user mood
def get_mood():
    mood = input("Enter your mood (happy/sad/angry/neutral): ").lower()
    return mood

# Function to get available time
def get_time():
    try:
        time = int(input("Enter free time in minutes: "))
        return time
    except ValueError:
        print("Invalid input! Setting default time = 10 mins")
        return 10

# Function to select content
def choose_content():
    print("Content types:", content_types)
    choice = input("Choose content type: ").lower()
    if choice not in content_types:
        print("Invalid choice! Random content selected.")
        choice = random.choice(content_types)
    return choice

# Decision-making function
def decision(mood, time, content):
    if mood == "angry" and content == "controversial":
        return "Avoid posting. Cool down first."
    elif time < 5:
        return "Just scroll, no interaction."
    elif content == "educational":
        return "Share the content."
    elif mood == "happy":
        return "Post something positive!"
    else:
        return "Like or comment on posts."

# Main function
def main():
    print("=== Social Media Decision App ===")
    
    mood = get_mood()
    time = get_time()
    content = choose_content()
    
    result = decision(mood, time, content)
    
    print("\n📊 Decision Result:")
    print("Mood:", mood)
    print("Time:", time, "minutes")
    print("Content:", content)
    print("👉 Suggestion:", result)

# Run program
if __name__ == "__main__":
    main()