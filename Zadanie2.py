with open('recipes.txt', encoding='utf=8') as f:
    strings = []
    for string in f:
        strings.append(string.rstrip('\n'))

cook_book = {}

# Проходим по строкам
num_str = 0
while num_str < len(strings):
    # Пропускаем пустые строки
    if strings[num_str] == '':
        num_str += 1
        continue
    
    # Берём название блюда
    name = strings[num_str]
    num_str += 1
    
    # Берём количество ингредиентов
    num_ingr = int(strings[num_str])
    num_str += 1
    
    # Собираем ингредиенты
    ingred = []
    for _ in range(num_ingr):
        str_ingr = strings[num_str]
        # Разделяем по символу |
        part = str_ingr.split('|')
        # Убираем лишние пробелы
        name_ingr = part[0].strip()
        quantity = int(part[1].strip())
        measure = part[2].strip()
        
        ingred.append({
            'ingredient_name': name_ingr,
            'quantity': quantity,
            'measure': measure
        })
        num_str += 1
    
    # Сохраняем в словарь
    cook_book[name] = ingred
print(cook_book)


def get_shop_list_by_dishes(dishes, person_count):
    shop_list = {}
    
    for dish in dishes:
        if dish not in cook_book:
            continue 
        
        for ingred in cook_book[dish]:
            name = ingred['ingredient_name']
            measure = ingred['measure']
            quantity = ingred['quantity'] * person_count
            
            if name in shop_list:
                shop_list[name]['quantity'] += quantity
            else:
                shop_list[name] = {'measure': measure, 'quantity': quantity}
    
    return shop_list

result = get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2)
print(result)