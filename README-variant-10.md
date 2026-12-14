# Решения лабораторных работ — вариант 10

**Все решения и выполненные проверки собраны в одном месте:** [Открыть каталог VARIANT-10](VARIANT-10/README.md).

Ветка `variant-10-labs` содержит реализации всех восьми лабораторных на Python. Seed по методичке: `30 + 10 = 40`.

## Содержание

- M1: ЛР-01 анализ сложности; ЛР-02 рекурсия, DynamicArray, Stack, Deque.
- M2: ЛР-03 Bubble/Insertion/Selection/QuickSort; ЛР-04 MergeSort/CountingSort/RadixSort/HeapSort.
- M3: ЛР-05 бинарное дерево поиска.
- M4: ЛР-06 линейный/бинарный/интерполяционный поиск; ЛР-07 наивный/KMP/Rabin–Karp/Boyer–Moore; ЛР-08 HashTable с цепочками.

Каждая лабораторная имеет отдельный файл реализации и `report_labNN.md` с описанием алгоритмов, оценками сложности, проверками и выводами.

## Запуск проверки

Из корня репозитория:

```bash
python M1-intro-and-basic-structures/solutions/run_all.py
```

Проверки сравнивают алгоритмы с эталонами стандартной библиотеки, проверяют инварианты, случайные операции, граничные случаи, стабильность сортировок и перекрывающиеся вхождения подстрок.

## Бенчмарки

```bash
python M1-intro-and-basic-structures/solutions/benchmark_all.py
```

Используются прогрев, пять измеряемых повторов и медиана. Результаты сохраняются в `variant-10-results/benchmark_summary.json`. Замеры зависят от окружения и предназначены для анализа тенденций.

## Данные варианта 10

Для генерации входов официальным генератором курса:

```bash
python scripts/generate_data.py --variant 10 --only arrays
python scripts/generate_data.py --variant 10 --only ops
python scripts/generate_data.py --variant 10 --only texts
python scripts/generate_data.py --variant 10 --only pairs
```

Паспорт наборов, использованных при подготовке: `variant-10-results/data_manifest.json`. Большие файлы данных намеренно не коммитятся; их можно повторно получить указанными командами.
