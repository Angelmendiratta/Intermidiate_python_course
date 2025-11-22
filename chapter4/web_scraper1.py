import requests
from bs4 import BeautifulSoup

url = "https://photographylife.com/what-is-photography"
response = requests.get(url) #headers ={"user-agent ": "17346289"})
html = response.content
soup = BeautifulSoup(html, "html.parser")
a_tags = soup.find_all("h2")#, class_ = "intro")

# for a_tag in a_tags:
#     print(a_tag.get_text())

# map_results = list(map(lambda a_tag: a_tag.get_text(), a_tags))
# print(map_results)
# print(requests.utils.default_headers())