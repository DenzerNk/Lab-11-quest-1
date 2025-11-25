import pandas as pd
data = {
    'Прізвище': ['Prikhodko', 'Kropyvnytskyi', 'Romanenko', 'Derizemlya', 'Zhuk', 'Kuryanov', 'Dubovets', 'Stroganov', 'Nikolaenko', 'Dubovets'],
    'Телефон': ["+380971112233", "+380662223344", "+380933334455", "+380504445566", "+380675556677", "+380996667788", "+380637778899", "+380958889900", "+380689990011", "+380960001122"],
    'Кількість_Дзвінків': [50, 120, 80, 200, 30, 90, 150, 60, 110, 40],
    'Вартість_Хвилини': [0.50, 0.35, 0.60, 0.25, 0.70, 0.40, 0.30, 0.55, 0.35, 0.65],
    'Оператор': ['Kyivstar', 'Vodafone', 'Kyivstar', 'Lifecell', 'Vodafone', 'Kyivstar', 'Lifecell', 'Vodafone', 'Kyivstar', 'Lifecell']
}
df = pd.DataFrame(data)
print("Створений DataFrame")
print(df)
print("\nПерші 3 рядки DataFrame (df.head(3)):")
print(df.head(3))
print("\nТипи даних (df.dtypes):")
print(df.dtypes)
print(f"\nКількість рядків і стовпців (df.shape): {df.shape}")
print("\nОписова статистика (df.describe()):")
print(df.describe())
df['Загальна_Вартість'] = df['Кількість_Дзвінків'] * df['Вартість_Хвилини']
print("\nDataFrame з стовпцем 'Загальна_Вартість':")
print(df[['Прізвище', 'Кількість_Дзвінків', 'Вартість_Хвилини', 'Загальна_Вартість']].head())
df_filtered = df[df['Вартість_Хвилини'] > 0.55]
print("\nЗаписи з Вартістю_Хвилини > 0.55 грн:")
print(df_filtered[['Прізвище', 'Вартість_Хвилини', 'Загальна_Вартість']])
df_sorted = df.sort_values(by='Загальна_Вартість', ascending=False)
print("\nДані, відсортовані за спаданням Загальної_Вартість:")
print(df_sorted[['Прізвище', 'Загальна_Вартість']].head())
df_grouped_mean = df.groupby('Оператор')['Кількість_Дзвінків'].mean().reset_index()
df_grouped_mean.rename(columns={'Кількість_Дзвінків': 'Середня_Кількість_Дзвінків'}, inplace=True)
print("\nСередня кількість дзвінків за Оператором:")
print(df_grouped_mean)
max_cost = df.groupby('Оператор')['Загальна_Вартість'].max().reset_index()
max_cost.rename(columns={'Загальна_Вартість': 'Макс_Загальна_Вартість_по_Оператору'}, inplace=True)
print("\nМаксимальна Загальна_Вартість по Операторах:")
print(max_cost)
unique_names_count = df['Прізвище'].nunique()
print(f"\nКількість унікальних прізвищ: {unique_names_count}")
print("Демонстрація базових розрахунків")
target_column = 'Кількість_Дзвінків'
target_name = 'Prikhodko'
print(df.loc[df['Прізвище'] == target_name, target_column])
prikhodko_calls = df[df['Прізвище'] == target_name][target_column].iloc[0]
print(f"\nКількість дзвінків для {target_name}: {prikhodko_calls}")
print(f"Середнє значення (всіх клієнтів) Кількість_Дзвінків = {df[target_column].mean():.2f}")
print(f"Сума (всіх клієнтів) Кількість_Дзвінків = {df[target_column].sum()}")
print(f"Мінімальна Кількість_Дзвінків(всіх клієнтів) = {df[target_column].min()}")
print(f"Максимальна Кількість_Дзвінків (всіх клієнтів) = {df[target_column].max()}")