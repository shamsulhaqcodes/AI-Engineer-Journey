import requests

url = "https://prod-main-api-704464-00tre1p1erm.compute.instacloud-edge.com/api/v1/public/randomusers/user/random"

def random_user():
    response = requests.get(url)
    data = response.json()

    if data["success"] and "data" in data:
        user_data = data["data"]
        name = user_data["login"]["username"]
        country = user_data["location"]["country"]
        email = user_data["email"]
        return name, country, email
    else:
        raise Exception("Failed to fetch data")

def main():
    try:
        name, country, email = random_user()
        print(f"Name: {name}\nCountry: {country}\nEmail: {email}")
    except Exception as  e:
        print(print(str(e)))

if __name__ == "__main__":
    main()

print(__name__)