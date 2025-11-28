import requests
from bs4 import BeautifulSoup
# web = requests.get("https://www.youtube.com/")
# print(web)
# html=web.content
# print(html)

# url = 'https://www.amazon.in/s?k=lights+for+decoration&crid=7O0281D97AN5&sprefix=light%2Caps%2C351&ref=nb_sb_ss_ts-doa-p_1_5'
# web = requests.get(url)

url ="https://www.youtube.com/results?search_query=data+science+interview"
web = requests.get(url)
print(web)

soup = BeautifulSoup(web.text,'html.parser')
# print(soup)
soup.prettify()
# print(soup.title)
# print(soup.p)
# tag = soup.html
# print(tag)
# print(soup.a)
# print(soup.fh1)

# navstr= soup.h1.string
# print(navstr)
# # print(soup.body)
# print(soup.find('h1'))
# print(soup.find_all("p"))

# finding element by class
# finding element by id

# finding element by class
divData =[]
class_data = soup.find_all('div',class_="ytd-shelf-renderer")
divData.append(class_data)
print(divData)

# finding element by id