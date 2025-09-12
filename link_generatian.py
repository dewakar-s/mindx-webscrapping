import requests
from bs4 import BeautifulSoup
from collections import deque
from urllib.parse import urlparse, urljoin
import os
import text_generation
import navigation_log

def bfs_crawler_with_log(start_url, max_depth):
  
    queue = deque([(start_url, 0, ['Home'])])
    visited = set([start_url])
    base_domain = urlparse(start_url).netloc
  

    print(f"Starting crawl from: {start_url} (Max Depth: {max_depth})")
    print("-" * 50)
    
    while queue:
        current_url, current_depth, current_path = queue.popleft()
        
        if current_depth > max_depth:
            continue
            
       
        navigation_log.write_navigation_log(current_path)

        
        print(f"Crawling (Depth {current_depth}): {current_url}")
        text_generation.text_in_page(current_url) 

        try:
            response = requests.get(current_url, timeout=5)
            soup = BeautifulSoup(response.text, 'html.parser')


            for link_tag in soup.find_all('a', href=True):
                href = link_tag['href']
                absolute_url = urljoin(current_url, href)
                parsed_url = urlparse(absolute_url)
                

                if parsed_url.scheme in ['http', 'https'] and \
                   parsed_url.netloc == base_domain and \
                   absolute_url not in visited:
                    
                    visited.add(absolute_url)
                    

                    page_name = navigation_log.clean_url_slug(absolute_url)
                    new_path = current_path + [page_name]
                    

                    queue.append((absolute_url, current_depth + 1, new_path))
                    
        except requests.exceptions.RequestException as e:
            print(f" Failed to fetch: {current_url} - {e}")
            
