
#!/bin/bash

# Обработка данных с переводом температуры в Фаренгейты
python main.py -i data/input.txt -o data/output.txt --mode process --fahrenheit

# Анализ погодных данных
python main.py -i data/input.txt -o data/analyze.txt --mode analyze --fahrenheit

# Получение статистики
python main.py -i data/input.txt -o data/stats.txt --mode stats

# Фильтрация по минимальному значению
python main.py -i data/input.txt -o data/filtered.txt --mode process --min-mm 15

# Нормализация с опорным значением
python main.py -i data/input.txt -o data/normalized.txt --mode process --reference 1000
