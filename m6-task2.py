def get_cats_info(path: str) -> list[dict]:
    cats_list = []
    
    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                try:
                    line_divs = line.split(',')
                    
                    if len(line_divs) == 3:
                        cat_id, cat_name, cat_age = line_divs
                        
                        cat_dict = {
                            "id": cat_id.strip(),
                            "name": cat_name.strip(),
                            "age": cat_age.strip()
                        }
                        
                        cats_list.append(cat_dict)
                    else:
                        print(f"Рядок '{line}' має неочікувану кількість полів (очікується 3).")

                except Exception as err:
                    print(f"Якась помилка в рядку '{line}': {err}")
                    
    except FileNotFoundError:
        print(f"Файл тут - '{path}' не знайдено.")
        return []

    return cats_list