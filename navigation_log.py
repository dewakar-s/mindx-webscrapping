from urllib.parse import urlparse

def clean_url_slug(url):

    path = urlparse(url).path.strip('/')
    if not path:
        return 'Home'
    return ' '.join(word.capitalize() for word in path.split('-'))

def write_navigation_log(path, log_file="scraped_log.txt"):
   
    path_str = " -> ".join(path)
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"{path_str}\n")
