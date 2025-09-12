import link_generatian
import text_generation
import json_uploading
import os 


website_link = input("Enter the starting URL: ").strip()
max_depth = int(input("enter the depth: "))

if os.path.exists("scraped_log.txt"):
        os.remove("scraped_log.txt")
if os.path.exists("scrapped_data.json"):
        os.remove("scrapped_data.json")

link_generatian.bfs_crawler_with_log(website_link, max_depth)
data = text_generation.list_data
json_uploading.upload_in_json(data)