# Алгоритми та структури даних

Матеріали курсу для C# і .NET 10.

- [Лабораторні та практичні роботи](LABS.md) містять умови, варіанти та інструкцію запуску прикладів.
- [Екзаменаційні завдання](exam/Tasks.md) містять умови та критерії.
- [Екзаменаційні білети](exam/%D0%B1%D1%96%D0%BB%D0%B5%D1%82%D0%B8/README.md) організовані за номерами.
- [Питання до екзамену 2026](exam-2026/Questions.md) — 30 питань з варіантами відповідей.
- [Екзаменаційні задачі 2026](exam-2026/Tasks.md) — 30 задач на C# за темами курсу.
- [Варіанти екзамену 2026](exam-2026/variants/README.md) — 40 варіантів (10 питань + 4 задачі в кожному).

## Лекції

Приклади запуску в лекціях отримано з культурою `en-US`. В українській локалі
(`uk-UA`) .NET виводить дробові числа з комою (`2,5`), групує тисячі пробілом
(`2 000`) і форматує дати як `01.01.0001`. Щоб вивід збігався з наведеним,
форматуйте числа з `CultureInfo.InvariantCulture` або на початку програми
задайте `CultureInfo.CurrentCulture = CultureInfo.InvariantCulture`.

| Лекція | Матеріали | Завдання |
| --- | --- | --- |
| 1 | [Конспект](Lecture-1/README.md) · [Приклади](Lecture-1/Examples.md) | [Завдання](Lecture-1/tasks.md) |
| 2 | [Конспект](Lecture-2/README.md) · [Приклади](Lecture-2/Examples.md) | [Завдання](Lecture-2/tasks.md) |
| 3 | [Конспект](Lecture-3/Readme.md) · [Приклади](Lecture-3/Examples.md) | [Завдання](Lecture-3/tasks.md) |
| 4 | [Конспект](Lecture-4/Readme.md) · [Приклади](Lecture-4/Examples.md) | [Завдання](Lecture-4/tasks.md) |
| 5 | [Конспект](Lecture-5/README.md) · [Приклади](Lecture-5/Examples.md) | [Завдання](Lecture-5/tasks.md) |
| 6 | [Конспект](Lecture-6/README.md) · [Приклади](Lecture-6/Examples.md) | [Завдання](Lecture-6/tasks.md) |
| 7 | [Конспект](Lecture-7/README.md) · [Приклади](Lecture-7/Examples.md) | [Завдання](Lecture-7/tasks.md) |
| 8 | [Конспект](Lecture-8/README.md) | [Завдання](Lecture-8/tasks.md) |
| 9 | [Конспект](Lecture-9/README.md) | [Завдання](Lecture-9/tasks.md) |
| 8–9 | [Спільні матеріали](Lecture-8-9/README.md) · [Приклади](Lecture-8-9/Examples.md) | [Завдання](Lecture-8-9/tasks.md) |
| 10–11 | [Спільні матеріали](Lecture-10-11/README.md) · [Приклади](Lecture-10-11/Examples.md) | [Завдання](Lecture-10-11/tasks.md) |

## Перевірка прикладів

Скрипт [`tools/check_examples.py`](tools/check_examples.py) компілює кожен блок
`` ```csharp `` як окрему програму C# 14 / .NET 10, запускає її і порівнює вивід
із блоком результату, що йде одразу після коду. Потрібні лише Python 3 і
.NET 10 SDK; з `--cpp` перевіряються також C++-програми (потрібен `clang++`
або `g++`).

```sh
python3 tools/check_examples.py            # усі приклади C#
python3 tools/check_examples.py Lecture-9  # лише файли, шлях яких містить Lecture-9
python3 tools/check_examples.py --cpp      # C# і C++
```

Блоки з позначками «НЕ КОМПІЛЮЄТЬСЯ», «не програма» або ❌, уривки методів
і заготовки з `NotImplementedException` скрипт не вважає помилками. Вивід із
замірами часу (`…` або позначка «орієнтовно»), гонками потоків і `std::hash`
він не порівнює. Підсумок показує, скільки блоків порівняно за виводом і
скільки пропущено з кожної причини; `--verbose` перелічує пропущені блоки.
Скрипт задає культуру `en-US` через `LANG`/`LC_ALL`, що діє на macOS і Linux;
у Windows з українською локаллю дробові числа дадуть розбіжності форматування.
