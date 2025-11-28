import requests
from bs4 import BeautifulSoup
from urllib.request import urlopen as uReq
import os

print("Aditi")

save_dir ="images/"
if not os.path.exists(save_dir):
    os.makedirs(save_dir)
    
 