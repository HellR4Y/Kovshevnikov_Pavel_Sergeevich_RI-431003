# Код из ноутбука ДЗ № 1 для построчного ревью.

# %%
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# загружаю данные из файла
df = pd.read_csv(
    '/content/SMSSpamCollection',
    sep='\t',
    header=None,
    names=['label', 'message']
)

# показываю первые 5 сообщений
df.head()


# %%
# сколько строк и столбцов
print("Размер таблицы:", df.shape)

# проверяю типы данных
print("\nТипы столбцов:")
print(df.dtypes)

# проверяю пропуски
print("\nПропущенные значения:")
print(df.isnull().sum())

# проверяю дубликаты
print("\nКоличество дубликатов:", df.duplicated().sum())

# считаю сообщения каждого класса
print("\nКоличество сообщений каждого класса:")
print(df['label'].value_counts())


# %%
plt.figure(figsize=(7, 5))

sns.countplot(data=df, x='label')

plt.title('Распределение SMS-сообщений по классам')
plt.xlabel('Класс сообщения')
plt.ylabel('Количество сообщений')

plt.show()


# %%
# добавляю столбец с длиной каждого сообщения
df['message_length'] = df['message'].str.len()

# считаю статистики длины сообщений для каждого класса
print(
    df.groupby('label')['message_length']
      .describe()
      .round(2)
)

# строю гистограмму
plt.figure(figsize=(9, 5))

sns.histplot(
    data=df,
    x='message_length',
    hue='label',
    bins=40,
    element='step',
    stat='count',
    common_norm=False
)

plt.title('Распределение длины SMS-сообщений')
plt.xlabel('Длина сообщения (символы)')
plt.ylabel('Количество сообщений')

plt.show()


# %%
from collections import Counter
import re

# разделяю сообщения на слова и приводю их к нижнему регистру
def get_words(text):
    return re.findall(r'\b[a-z]+\b', text.lower())

# объединяю сообщения каждого класса и считаю слова
ham_words = Counter(
    word
    for message in df[df['label'] == 'ham']['message']
    for word in get_words(message)
)

spam_words = Counter(
    word
    for message in df[df['label'] == 'spam']['message']
    for word in get_words(message)
)

# вывожу 15 самых частых слов
print("Самые частые слова в обычных сообщениях:")
print(ham_words.most_common(15))

print("\nСамые частые слова в спаме:")
print(spam_words.most_common(15))


# %%
# получаб 10 самых частых слов в каждом классе
ham_top = ham_words.most_common(10)
spam_top = spam_words.most_common(10)

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# график для обычных сообщений
sns.barplot(
    x=[count for word, count in ham_top],
    y=[word for word, count in ham_top],
    ax=axes[0]
)
axes[0].set_title('Частые слова в обычных SMS')
axes[0].set_xlabel('Количество употреблений')
axes[0].set_ylabel('Слово')

# график для спама
sns.barplot(
    x=[count for word, count in spam_top],
    y=[word for word, count in spam_top],
    ax=axes[1]
)
axes[1].set_title('Частые слова в спаме')
axes[1].set_xlabel('Количество употреблений')
axes[1].set_ylabel('Слово')

plt.tight_layout()
plt.show()


# %%
# смотрю несколько повторяющихся сообщений
duplicates = df[df.duplicated(keep=False)]

print("Всего строк, относящихся к дубликатам:", len(duplicates))
print("\nПримеры повторяющихся сообщений:")

display(
    duplicates[['label', 'message']]
    .sort_values('message')
    .head(10)
)
