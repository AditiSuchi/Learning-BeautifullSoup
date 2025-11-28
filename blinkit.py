import requests
from bs4 import BeautifulSoup



url ="https://blinkit.com/cn/fresh-vegetables/cid/1487/1489"
response = requests.get(url)
html_content = response.text
print(html_content)


soup = BeautifulSoup(html_content,'html.parser')
print(soup.find('div', class_="Product__UpdatedImage-sc-11dk8zk-4 gxgUmT"))
soup.prettify()
print(soup.title)
print(soup.p)
# Parse the HTML
# soup = BeautifulSoup(html_content, 'html.parser')


# Extract data
# title = soup.title.text
# all_links = [a['href'] for a in soup.find_all('a', href=True)]

# print("Page Title:", title)
# print("All Links:", all_links)

# soup = BeautifulSoup(web.text,'html.parser')
# print(soup.find('div', class_="Product__UpdatedImage-sc-11dk8zk-4 gxgUmT"))




# from bs4 import BeautifulSoup
# import requests

# # Blinkit vegetables page URL
# url = "https://blinkit.com/cn/fresh-vegetables/cid/1487/1489"  
# headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
# }

# response = requests.get(url, headers=headers)

# if response.status_code == 200:
#     soup = BeautifulSoup(response.text, "html.parser")

    
#     products = soup.find_all("div", class_="Product__UpdatedImage-sc-11dk8zk-4 gxgUmT")

#     for product in products:
#         name = product.find("div").text.strip()  # Example, replace with the correct tag/class
#         price = product.find("span", class_="price").text.strip()
#         print(f"Product: {name}, Price: {price}")
# else:
#     print("Failed to fetch the page. Status code:", response.status_code)
