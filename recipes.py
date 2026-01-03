File_Name = "recipes.txt"
Separator = "\n---RECIPE_END---"

def load_recipes():
    recipes = []
    try:
        with open(File_Name, 'r', encoding="utf-8") as file:
            content = file.read()
            raw_recipes = content.strip().split(Separator)
            for raw in raw_recipes:
                raw = raw.strip()
                if not raw:
                    continue

                parts = raw.split('\n\n')
                if len(parts) >= 3:
                    title = parts[0].replace("Название: ", "").strip()
                    ingredients = parts[1].replace("Ингредиенты:\n", "").strip()
                    instructions =  parts[2].replace("Интрукция:\n", "").strip()

                    recipes.append({
                        "title": title,
                        "ingredients": ingredients,
                        "instructions": instructions
                    })

    except FileNotFoundError:
        print("Файл с рецептами не найден. Создано новая книга рецептов.")
    except Exception as e:
        print(f"⁉️ Возникла ошибка при чтении файла: {e}")
    return recipes

def save_recipes(recipes):
    try:
        with open(File_Name, 'w', encoding="utf-8") as file:
            for recipe in recipes:
                file.write(f"Название: {recipe['title']}\n\n")
                file.write(f"Ингредиенты:\n{recipe['ingredients']}\n\n")
                file.write(f"Интрукция:\n{recipe['instructions']}\n")
                file.write(f"{Separator}\n")

        print("\n📔 Рецепты сохранены.")
    except Exception as e:
        print(f"⁉️ Возникла ошибка при сохранении файла: {e}")

def add_recipe(recipes):
    print("\n---Добавление нового рецепта---")
    title = input("🧑‍🍳Введите название рецепта: ").strip()
    ingredients = input("🧑‍🍳Введите ингредиенты (через кому или с новой строчки): ").strip()
    instructions = input("🧑‍🍳Введите интрукцию приготовления: ").strip()

    if title and ingredients and instructions:
        new_recipe = {
            "title": title,
            "ingredients": ingredients,
            "instructions": instructions
        }
        recipes.append(new_recipe)
        print(f"\n✅ Рецепт '{title}' добавлен.")
    else:
        print("❌ Не можно добавить рецепт с пустыми полями.")

    return recipes

def view_recipe_titles(recipes):
    if not recipes:
        print("\nКнига рецептов пуста. Добавь что-нибудь!")
        return False
    
    print("\n---Названия Рецептов---")
    for index, recipe in enumerate(recipes, 1):
        print(f"{index}. {recipe['title']}")
    print("-----------------------")
    return True

def view_single_recipe(recipes):
    if not view_recipe_titles(recipes):
        return
    
    try:
        recipe_num = int(input("Введите НОМЕР рецепта для просмотра деталей: "))

        if 1 <= recipe_num <= len(recipes):
            recipe = recipes[recipe_num - 1]
            print(f"\n====🍽️ {recipe['title'].upper()}====")
            print(f"\nИнгредиенты:")
            print(recipe['ingredients'])
            print(f"\nИнструкция:")
            print(recipe['instructions'])
            print("=====================================================")
        else:
            print("❌ Некоректный номер рецепта. Попробуйте снова.")
    
    except ValueError:
        print("❌ Пожалуйста, введите число. Попробуйте снова.")
    except Exception as e:
        print(f"❓ Возникла неизвестная ошибка: {e}")

def edit_recipe(recipes):
    if not view_recipe_titles(recipes):
        return recipes
    try:
        recipe_num = int(input("Введите НОМЕР рецепта для редактирования: "))

        if 1 <= recipe_num <= len(recipes):
            recipe = recipes[recipe_num - 1]
            print(f"\n---Редактирование рецепта: {recipe['title']}---")
            print("❕ Оставьте поле пустым, чтобы не менять текущее значение.")
            new_title = input(f"🧑‍🍳 Новое название [{recipe['title']}]: ").strip()
            new_ingredients = input(f"🧑‍🍳 Новые ингредиенты:\n{recipe['ingredients']}\n").strip()
            new_instructions = input(f"🧑‍🍳 Новая инструкция:\n{recipe['instructions']}\n").strip()

            if new_title:
                recipe['title'] = new_title
            if new_ingredients:
                recipe['ingredients'] = new_ingredients
            if new_instructions:
                recipe['instructions'] = new_instructions
            print(f"\n✅ Рецепт '{recipe['title']}' обновлен.")
        else:
            print("❌ Некоректный номер рецепта. Попробуйте снова.")
    except ValueError:
        print("❌ Пожалуйста, введите число. Попробуйте снова.")
    except Exception as e:
        print(f"❓ Возникла неизвестная ошибка: {e}")
    return recipes

def main():
    recipes = load_recipes()

    while True:
        print("\n=====================================================")
        print("=================📔 Recipe Book MVP==================")
        print("=====================================================")
        print("1. Просмотреть список рецептов")
        print("2. Просмотреть детали рецепта")
        print("3. Добавить новый рецепт")
        print("4. Редактирование рецепта")
        print("5. Сохранить и выйти")

        choice = input("Выберите опцию (введите номер): ")

        if choice == '1':
            view_recipe_titles(recipes)
        elif choice == '2':
            view_single_recipe(recipes)
        elif choice == '3':
            recipes = add_recipe(recipes)
        elif choice == '4':
            recipes = edit_recipe(recipes)
        elif choice == '5':
            save_recipes(recipes)
            print("Приятного аппетита! До свидания!")
            break
        else:
            print("❌ Некоректный выбор. Пожалуйста, введите число от 1 до 4.")

if __name__ == "__main__":
    main()