# Варіант 12

**Курс:** Алгоритми та структури даних (2026)
**Мова:** C# (.NET 10, `ImplicitUsings` увімкнено)

---

## Частина 1. Тестові питання (10 питань)

У кожному питанні правильний варіант рівно один.

### 1. Що виведе програма?

```csharp
int[] a = [1, 2, 3];
Change(a);
Console.Write(string.Join(" ", a));

static void Change(int[] x)
{
    x[0] = 9;
    x = [7, 7, 7];
}
```

- **А.** `7 7 7`
- **Б.** `1 2 3`
- **В.** `9 2 3`
- **Г.** `9 7 7`

### 2. Що виведе програма?

```csharp
int[][] graph = [[2, 1], [3], [4, 1], [5], [3], []];
var visited = new bool[graph.Length];
var queue = new Queue<int>();
var order = new List<int>();
queue.Enqueue(0);
visited[0] = true;
while (queue.Count > 0)
{
    int u = queue.Dequeue();
    order.Add(u);
    foreach (int v in graph[u])
    {
        if (visited[v]) continue;
        visited[v] = true;
        queue.Enqueue(v);
    }
}
Console.Write(string.Join(" ", order));
```

- **А.** `0 2 1 4 3 5`
- **Б.** `0 2 1 3 4 5`
- **В.** `0 1 2 3 4 5`
- **Г.** `0 2 4 3 5 1`

### 3. Що виведе програма?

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

### 4. Що виведе програма?

```csharp
F(3);

static void F(int n)
{
    if (n == 0) return;
    Console.Write(n);
    F(n - 1);
    Console.Write(n);
}
```

- **А.** `321321`
- **Б.** `123321`
- **В.** `321123`
- **Г.** `123123`

### 5. Чому дорівнює постфіксний вираз `5 1 2 + 4 * + 3 -`?

- **А.** 14
- **Б.** 26
- **В.** 6
- **Г.** 20

### 6. Що виведе програма?

```csharp
var a = new HashSet<int> { 1, 2, 3, 4 };
a.SymmetricExceptWith(new[] { 3, 4, 5 });
Console.Write(string.Join(" ", a.Order()));
```

- **А.** `1 2 3 4 5`
- **Б.** `1 2`
- **В.** `3 4`
- **Г.** `1 2 5`

### 7. Що виведе програма?

```csharp
int[] a = [1, 2, 3];
int[] b = a;
int[] c = (int[])a.Clone();
b[0] = 10;
c[1] = 20;
Console.Write(string.Join(" ", a));
```

- **А.** `10 2 3`
- **Б.** `10 20 3`
- **В.** `1 2 3`
- **Г.** `1 20 3`

### 8. Який обхід BST видає ключі за зростанням?

- **А.** Level-order
- **Б.** Postorder
- **В.** Preorder
- **Г.** Inorder

### 9. Чи можна у сучасному .NET перехопити переповнення стека через `try/catch`?

- **А.** Ні, процес завершиться аварійно
- **Б.** Так, але лише в режимі Release
- **В.** Так, через `catch (StackOverflowException)`
- **Г.** Так, через `catch (Exception)`

### 10. Що виведе програма?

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

### Задача 2. Узагальнення (generics)

`int CountIf<T>(T[] a, Func<T, bool> predicate)`

Напишіть узагальнений метод, який повертає кількість елементів, що задовольняють умову. LINQ не використовуйте.

- **Вхід:** `[1, 2, 3, 4, 5, 6], x => x % 2 == 0`
- **Вихід:** `3`

### Задача 3. Стек та черга

`bool IsBalanced(string s)`

Використовуючи `Stack<char>`, перевірте збалансованість дужок `()`, `[]`, `{}`. Рядок містить лише дужки; порожній рядок збалансований.

- **Вхід:** `"{[()]}"`
- **Вихід:** `true`

- **Вхід:** `"{[(])}"`
- **Вихід:** `false`

- **Вхід:** `"(("`
- **Вихід:** `false`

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
