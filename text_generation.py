import requests
from bs4 import BeautifulSoup
from collections import deque
import json

list_data = []
def text_in_page(url):
   html_text = requests.get(url).text
   soup = BeautifulSoup(html_text,'lxml')
   for script_or_style in soup(['script', 'style']):
            script_or_style.extract()
   text_content = soup.body.get_text(strip=True)
    
   
   if text_content:
    
        data_to_save = {
        "url": url,
        "text_content": text_content
        }
        list_data.append(data_to_save)
   


   
