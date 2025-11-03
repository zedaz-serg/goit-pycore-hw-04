def total_salary(path: str) -> tuple[int, int]:
    total_sum = 0
    devs_count = 0

    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                try:
                    line_divs = line.split(',')
                    if len(line_divs) == 2:
                        salary_str = line_divs[1].strip()
                        salary = int(salary_str)
                        total_sum += salary
                        devs_count += 1
                    else:
                        print(f"Рядок '{line}' в не придатному форматі")

                except ValueError:
                    print(f"Зарплата у рядку '{line}' не є числом.")

    except FileNotFoundError:
        print(f"Файл тут - '{path}' не знайдено.")
        return (0, 0)

    if devs_count > 0:
        average_salary = total_sum // devs_count
    else:
        average_salary = 0
        print(f"Цей файл - '{path}' має невірне наповнення")

    #print(str(total_sum)+' '+str(average_salary))
    return (total_sum, average_salary)