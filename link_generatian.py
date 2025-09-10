import requests
from bs4 import BeautifulSoup
from collections import deque
from urllib.parse import urlparse, urljoin
import text_generation


def bfs_crawler_part1(start_url, max_depth):
    queue = deque([(start_url, 0)])
    visited = set([start_url])
    base_domain = urlparse(start_url).netloc
    print(base_domain)
    print(f"Starting crawl from: {start_url} (Max Depth: {max_depth})")
    print("-" * 50)
    while queue:
        current_url, current_depth = queue.popleft()
        if current_depth > max_depth:
            continue

        print(f"Crawling (Depth {current_depth}): {current_url}")
        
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
                    queue.append((absolute_url, current_depth + 1))
                    text_generation.text_in_page(absolute_url)
        except requests.exceptions.RequestException as e:
            print(f" Failed to fetch: {current_url} - {e}")
        
    print(visited)

website_link = "https://themindx.com/"
max_depth = 2 
bfs_crawler_part1(website_link, max_depth)
