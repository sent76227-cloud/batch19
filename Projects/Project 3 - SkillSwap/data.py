import json, os

def load_students(path):
    if not os.path.exists(path): return []
    try:
        with open(path,'r',encoding='utf-8') as f: data=json.load(f); return data if isinstance(data,list) else []
    except (json.JSONDecodeError,OSError): return []

def save_students(path,students):
    folder=os.path.dirname(path)
    if folder and not os.path.exists(folder): os.makedirs(folder)
    with open(path,'w',encoding='utf-8') as f: json.dump(students,f,indent=4,ensure_ascii=False)
