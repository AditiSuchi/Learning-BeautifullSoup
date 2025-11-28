import requests
from bs4 import BeautifulSoup



url ="https://www.nykaa.com/makeup/face/face-blush/c/235?color_filter=15514&plpwidgets=false&transaction_id=fa70af44aaa1d5f7f0db4ddfaf2e452e&intcmp=nykaa:plp:desktop-category-listing:235:shop-by-colour:SLIDING_WIDGET_V2:3:Pink:-1:fa70af44aaa1d5f7f0db4ddfaf2e452e"
web = requests.get(url)
print(web)

soup = BeautifulSoup(web.text,'html.parser')
print(soup.find('div', class_="css-ifdzs8"))