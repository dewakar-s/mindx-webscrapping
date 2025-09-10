import requests
from bs4 import BeautifulSoup
from collections import deque
import json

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
        file_name = "page_text.json"
        with open(file_name, 'w', encoding='utf-8') as f:
            json.dump(data_to_save, f, ensure_ascii=False, indent=4)
            print(f"\nSuccessfully saved text to {file_name}")

   
