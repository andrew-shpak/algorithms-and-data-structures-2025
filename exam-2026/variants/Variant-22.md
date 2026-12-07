# Варіант 22

**Курс:** Алгоритми та структури даних (2026)
**Мова:** C# (.NET 10, `ImplicitUsings` увімкнено)

---

## Частина 1. Тестові питання (10 питань)

У кожному питанні правильний варіант рівно один.

### 1. Що виведе програма?

```csharp
int x = 5;
Change(x);
Console.Write(x);
ChangeRef(ref x);
Console.Write($" {x}");

static void Change(int n) => n = 10;
static void ChangeRef(ref int n) => n = 10;
```

- **А.** `10 10`
- **Б.** `10 5`
- **В.** `5 5`
- **Г.** `5 10`

### 2. Що виведе програма?

```csharp
Console.Write(new PointR(1, 2) == new PointR(1, 2));
Console.Write(" ");
Console.Write(new PointC(1, 2) == new PointC(1, 2));

record PointR(int X, int Y);

class PointC(int x, int y)
{
    public int X { get; } = x;
    public int Y { get; } = y;
}
```

- **А.** `True False`
- **Б.** `False True`
- **В.** `True True`
- **Г.** `False False`

### 3. Що виведе програма?

```csharp
int score = 75;
string grade = score switch
{
    >= 90 => "A",
    >= 75 => "B",
    >= 60 => "C",
    _ => "F"
};
Console.Write(grade);
```

- **А.** `A`
- **Б.** `F`
- **В.** `B`
- **Г.** `C`

### 4. Що виведе програма?

```csharp
var p1 = new Point(1, 2);
var p2 = p1 with { Y = 5 };
Console.Write($"{p1.Y} {p2.Y} {p1 == p2}");

record Point(int X, int Y);
```

- **А.** `2 5 True`
- **Б.** `5 5 False`
- **В.** `5 5 True`
- **Г.** `2 5 False`

### 5. Що виведе програма?

```csharp
int[] a = [2, 4, 1, 3, 5];
var p = new int[a.Length + 1];
for (int i = 0; i < a.Length; i++)
    p[i + 1] = p[i] + a[i];
Console.Write(p[4] - p[1]);
```

- **А.** `10`
- **Б.** `13`
- **В.** `8`
- **Г.** `4`

### 6. Що виведе програма?

```csharp
int[] a = [1, 3, 4, 6, 8, 11];
int l = 0, r = a.Length - 1;
while (l < r && a[l] + a[r] != 10)
{
    if (a[l] + a[r] < 10) l++;
    else r--;
}
Console.Write($"{a[l]} {a[r]}");
```

- **А.** `4 8`
- **Б.** `4 6`
- **В.** `3 8`
- **Г.** `1 8`

### 7. Що виведе програма?

```csharp
int[] a = [3, -5, 4, -1, 2, -6, 3];
int current = a[0], best = a[0];
for (int i = 1; i < a.Length; i++)
{
    current = Math.Max(a[i], current + a[i]);
    best = Math.Max(best, current);
}
Console.Write(best);
```

- **А.** `4`
- **Б.** `6`
- **В.** `5`
- **Г.** `3`

### 8. Що виведе програма?

```csharp
int[] a = [1, 2, 3, 4, 5];
Array.Reverse(a);
Array.Reverse(a, 0, 2);
Array.Reverse(a, 2, 3);
Console.Write(string.Join(" ", a));
```

- **А.** `2 3 4 5 1`
- **Б.** `4 5 1 2 3`
- **В.** `5 4 3 2 1`
- **Г.** `3 4 5 1 2`

### 9. Чому дорівнює постфіксний вираз `5 1 2 + 4 * + 3 -`?

- **А.** 14
- **Б.** 26
- **В.** 6
- **Г.** 20

### 10. Орієнтовані ребра: 0→1 (4), 0→2 (1), 2→1 (2), 1→3 (1), 2→3 (5). Яка найкоротша відстань від 0 до 3?

- **А.** 6
- **Б.** 5
- **В.** 3
- **Г.** 4

---

## Частина 2. Практичні задачі (4 задачі)

Запис на зразок `[1, 2, 3]` у рядках «Вхід» і «Вихід» позначає вміст колекції.

### Задача 1. Рекурсія

`int SumDigits(int n)`

Напишіть рекурсивний метод, який повертає суму цифр невід'ємного числа.

- **Вхід:** `40725`
- **Вихід:** `18`

- **Вхід:** `0`
- **Вихід:** `0`

### Задача 2. Стек та черга

`List<string> GenerateBinary(int n)`

Використовуючи `Queue<string>`, згенеруйте двійкові записи чисел від 1 до `n`.

- **Вхід:** `5`
- **Вихід:** `["1", "10", "11", "100", "101"]`

### Задача 3. Хеш-таблиці

`int FirstUniqueChar(string s)`

Поверніть індекс першого символу, який трапляється в рядку рівно один раз, або `-1`, якщо такого немає.

- **Вхід:** `"swiss"`
- **Вихід:** `1`

- **Вхід:** `"aabb"`
- **Вихід:** `-1`

### Задача 4. AVL-дерева

Для задачі з дерев використовуйте такий вузол:

```csharp
class TreeNode(int value)
{
    public int Value = value;
    public TreeNode? Left;
    public TreeNode? Right;
}
```

`int GetBalance(TreeNode? node)`

Обчисліть баланс-фактор вузла: висота лівого піддерева мінус висота правого. Для `null` поверніть `0`.

- **Вхід:** корінь звичайного BST після вставок 30, 20, 40, 10, 25, 5
- **Вихід:** `2`
