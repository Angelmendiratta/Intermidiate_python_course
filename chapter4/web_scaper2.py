import requests
from bs4 import BeautifulSoup

url = "https://www.djangoproject.com/"
response = requests.get(url)
soup = BeautifulSoup(response.content, "html.parser")

blogs = soup.find_all("div", class_="column-container")

for blog in blogs:
    title_tag = blog.find("div", class_="section")
    if title_tag:  # check if it exists before calling get_text
        print(title_tag.get_text())
