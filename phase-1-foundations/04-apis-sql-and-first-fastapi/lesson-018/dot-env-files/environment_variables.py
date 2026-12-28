import os
from dotenv import load_dotenv

dotenv_path = load_dotenv()
print(dotenv_path)

API_KEY = os.getenv("KEY")
PASSWORD = os.getenv("PASSWORD")

print(API_KEY)
print(PASSWORD)
print(os.getenv("KEY"))
# print(os.environ["KEI"])    # crashes with KeyError if missing

'''
Use getenv for optional settings and os.environ[...]
for required ones, so a missing value fails immediately.
'''