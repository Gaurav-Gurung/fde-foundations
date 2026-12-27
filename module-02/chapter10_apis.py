# import requests

# try: 
#     response = requests.get("https://api.github.com/users/Gaurav-Gurung", timeout=10)
#     print(response.status_code)
# except requests.exceptions.Timeout:
#     print("GitHub took too long to respond. Try again.")
# except requests.exceptions.ConnectionError:
#     print("No internet connection. Check your Wi-Fi and try again.")


# data = response.json()
# print(data["login"])
# print(data["id"])
    
# updated = data["updated_at"]
# parts = updated.split("T")
# print(f"Last updated at {parts[0]}")


# 10.7 Practice
# File: module-02/chapter10_apis.py. Run after every change; send the code and the output.
# We do (fill the blanks): print your followers and following counts.
# import requests

# response = requests.get("https://api.github.com/users/Gaurav-Gurung", timeout=10)
# data = response.______()
# followers = data["__________"]
# following = data["__________"]
# print(f"Followers: {followers}")
# print(f"Following: {following}")
# Expected (on the day of writing):
# Followers: 0
# Following: 2
# You do:
# 1.  Repo counter. Ask for a username. Print <username> has <n> public repos. Unknown user → No such user. 
# Test: Gaurav-Gurung → Gaurav-Gurung has 2 public repos.; this-user-does-not-exist-98765 → No such user.
# 2.  Location on the card. Add a Location : line to the Step 10I card. GitHub sends null when it isn’t set, so print (not set) then. Test with your own account → Location : (not set).
# 3.  Offline test. Turn Wi-Fi off, run the 10I program, type your username → No internet connection. and the program asks again, with no crash. Turn Wi-Fi on, type q.
# Commit when all three pass: git add ., git status, git commit -m "Chapter 10: APIs, requests, JSON", git push.


# Fill in the blanks:

import requests

# response = requests.get("https://api.github.com/users/Gaurav-Gurung", timeout=10)
# data = response.json()
# followers = data["followers"]
# following = data["following"]
# print(f"Followers: {followers}")
# print(f"Following: {following}")


# 1.  Repo counter. Ask for a username. Print <username> has <n> public repos. Unknown user → No such user. 
# Test: Gaurav-Gurung → Gaurav-Gurung has 2 public repos.; this-user-does-not-exist-98765 → No such user.


# def get_profile(username):
#     url = f"https://api.github.com/users/{username}"

#     try:
#         response = requests.get(url, timeout=10)
#     except requests.exceptions.Timeout:
#         print("GitHub taking too long to respond. Try after sometime.")
#         return None
#     except requests.exceptions.ConnectionError:
#         print("Could not connect, check your internet and try again.")
#         return None

#     if response.status_code == 404:
#         print(f"No user found as {username}")
#         return None
    
#     if response.status_code != 200:
#         print(f"GitHub refused (status{response.status_code}). Try again later.")
#         return None

#     return response.json()


# while True:
#     username = input("Enter username or q to quit: ").strip()

#     if username == "q":
#         print("Goodbye!")
#         break

#     if username == "":
#         print("username cannot be empty")
#         continue

#     data = get_profile(username)

#     if data == None:
#         continue
#     repos = data["public_repos"]
#     print(f"{username} has {repos} public repos.")

# 2.  Location on the card. Add a Location : line to the Step 10I card. 
# GitHub sends null when it isn’t set, so print (not set) then. 
# Test with your own account → Location : (not set).


def get_profile(username):
    url = f"https://api.github.com/users/{username}"

    try:
        response = requests.get(url, timeout=10)
    except requests.exceptions.Timeout:
        print("GitHub taking too long to respond. Try after sometime.")
        return None
    except requests.exceptions.ConnectionError:
        print("Could not connect, check your internet and try again.")
        return None

    if response.status_code == 404:
        print(f"No user found as {username}")
        return None
    
    if response.status_code != 200:
        print(f"GitHub refused (status{response.status_code}). Try again later.")
        return None

    return response.json()

def show_profile(data):
    login = data["login"]
    name = data["name"]

    if name == None:
        name = "(No name set)"

    location = data["location"]

    if location == None:
        location = "(Not set)"

    repos = data["public_repos"]
    followers = data["followers"]
    created = data["created_at"]
    parts = created.split("T")
    joined = parts[0]

    print("----------------------------------------")
    print(f"Username : {login}")
    print(f"Name     : {name}")
    print(f"Location : {location}")           
    print(f"Repos    : {repos}")
    print(f"Followers: {followers}")
    print(f"Joined   : {joined}")
    print("------------------------------")


while True:
    username = input("Enter username or q to quit: ").strip()

    if username == "q":
        print("Goodbye!")
        break

    if username == "":
        print("Type a username")
        continue

    data = get_profile(username)

    if data == None:
        continue
    show_profile(data)

# 3.  Offline test. Turn Wi-Fi off, run the 10I program, type your username → No internet connection. and the program asks again, with no crash. Turn Wi-Fi on, type q.
# Commit when all three pass: git add ., git status, git commit -m "Chapter 10: APIs, requests, JSON", git push.