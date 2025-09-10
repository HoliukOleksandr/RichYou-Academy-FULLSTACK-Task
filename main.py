import pandas as pd
import numpy as np

# --- 1. Генерація початкового файлу ---
def generate_random_matrix():
    numbers = np.random.permutation(np.arange(1, 101))
    df = pd.DataFrame(
        numbers.reshape(10, 10),
        columns=[f"{i + 1}" for i in range(10)]
    )
    df.to_csv("random_numbers.csv", index=False)

generate_random_matrix()

# --- 2. Зчитування у DataFrame ---
df = pd.read_csv("random_numbers.csv")

# налаштування pandas для повного виводу
pd.set_option("display.max_rows", None)
pd.set_option("display.max_columns", None)

print("Початковий DataFrame:")
print(df)

# --- 3. Обчислення сум ---
df_with_sums = df.copy()

# сума стовпців (додаємо внизу)
col_sums = df_with_sums.sum()
df_with_sums.loc["Сума рядків"] = col_sums

# сума рядків (додаємо праворуч)
df_with_sums["Сума стовпців"] = df_with_sums.sum(axis=1)

print("\nDataFrame з сумами:")
print(df_with_sums)

# --- 4. Пошук чисел ---
print("\nПозиції чисел, кратних 5:")
multiples_of_5 = np.argwhere(df.values % 5 == 0)
for r, c in multiples_of_5:
    print(f"Число {df.iat[r, c]} знаходиться у рядку {r+1}, стовпчику {c+1}")

# пошук числа 42
result = np.argwhere(df.values == 42)
if len(result) > 0:
    r, c = result[0]
    print(f"\nЧисло 42 знаходиться у рядку {r+1}, стовпчику {c+1}")
else:
    print("\nЧисло 42 відсутнє у таблиці")

# --- 5. Сортування ---
sorted_numbers = np.sort(df.values.flatten())
sorted_df = pd.DataFrame(
    sorted_numbers.reshape(10, 10),
    columns=[f"{i+1}" for i in range(10)]
)
sorted_df.to_excel("sorted_numbers.xlsx", index=False)

print("\nВідсортований DataFrame:")
print(sorted_df)

# --- 6. Додатково: числа → літери ---
def number_to_letters(n):
    result = ""
    while n > 0:
        n -= 1
        result = chr(97 + (n % 26)) + result
        n //= 26
    return result

letters_df = df.map(number_to_letters)
letters_df.to_csv("letters.csv", index=False)

print("\nDataFrame з літерами:")
print(letters_df)
