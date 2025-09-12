import json

def upload_in_json(data_retrived):
    file_name = "scrapped_data.json"
    with open(file_name, 'w', encoding='utf-8') as f:
        json.dump(data_retrived, f, ensure_ascii=False, indent=4)
        print(f"\nSuccessfully saved text to {file_name}")