# Лекції 8–9 — Прості задачі на бінарні дерева

[Матеріал лекції](Examples.md) · [Окремий набір на Union-Find](../Lecture-8/tasks.md)

Використовуйте C# і вузол із полями `Value`, `Left`, `Right`; відсутня дитина — `null`. Невеликі дерева створюйте вручну. Запис `v(left, right)` нижче описує дерево, `—` — відсутню дитину, а число без дужок — листок. Парсер цього запису реалізовувати не потрібно.

**Усього: 19 завдань із повними реалізаціями та очікуваним виводом.**

Нові завдання з явними вхідними та вихідними даними:

- [16. DFS — три обходи в глибину](#завдання-16-dfs--три-обходи-в-глибину)
- [17. BFS — обхід у ширину](#завдання-17-bfs--обхід-у-ширину)
- [18. Вставка в AVL-дерево](#завдання-18-вставка-в-avl-дерево)
- [19. Перевірка червоно-чорного дерева](#завдання-19-перевірка-червоно-чорного-дерева)

> **Запуск реалізацій:** C# 14 / .NET 10. Встановіть .NET 10 SDK. Створіть консольний проєкт через `dotnet new console --framework net10.0`, замініть `Program.cs` одним повним блоком `csharp` і виконайте `dotnet run`. Кожен блок незалежний; класи й методи з інших завдань копіювати не потрібно. Для порожніх результатів у виводі використовуємо `[]`; логічні значення C# друкує як `True` / `False`.

## Завдання 1. Дзеркальне дерево

Метод `Mirror(root)` міняє місцями ліве й праве піддерева **кожного** вузла. Можна змінювати початкове дерево.

**Вимоги:** обробіть `null` як базовий випадок. Перевіряйте значення та посилання дітей, а не лише порядок друку.

| Дерево до | Дерево після |
|---|---|
| `1(2(4, —), 3)` | `1(3, 2(—, 4))` |
| `7` | `7` |
| `—` | `—` |

**Самостійно:** застосуйте `Mirror` двічі; має відновитися початкова структура.

<details>
<summary>Повна реалізація на C#</summary>

```csharp
using System;
using System.Collections.Generic;

Node?[] examples = { new Node(1, new Node(2, new Node(4)), new Node(3)), new Node(7), null };
foreach (Node? root in examples)
{
    Mirror(root);
    Console.WriteLine(Describe(root));
    Mirror(root);
    Console.WriteLine($"Двічі: {Describe(root)}");
}

static void Mirror(Node? root)
{
    if (root is null)
    {
        return;
    }
    (root.Left, root.Right) = (root.Right, root.Left);
    Mirror(root.Left);
    Mirror(root.Right);
}

static string Describe(Node? root)
{
    if (root is null)
    {
        return "—";
    }
    if (root.Left is null && root.Right is null)
    {
        return root.Value.ToString();
    }
    return $"{root.Value}({Describe(root.Left)}, {Describe(root.Right)})";
}

public sealed class Node(int value, Node? left = null, Node? right = null)
{
    public int Value { get; } = value;
    public Node? Left { get; set; } = left;
    public Node? Right { get; set; } = right;
}
```

**Очікуваний вивід:**

```text
1(3, 2(—, 4))
Двічі: 1(2(4, —), 3)
7
Двічі: 7
—
Двічі: —
```

</details>

## Завдання 2. Чи однакові два дерева

Метод `SameTree(a, b)` повертає `true`, лише якщо дерева мають однакові значення **й однакову структуру**. Положення лівої та правої дитини має значення.

**Вимоги:** спочатку розгляньте випадки двох `null` та лише одного `null`, потім порівнюйте корені й відповідні піддерева.

| Перше дерево | Друге дерево | Результат |
|---|---|---|
| `1(2, 3)` | `1(2, 3)` | `true` |
| `1(2, —)` | `1(—, 2)` | `false` |
| `1(2, 3)` | `1(2, 4)` | `false` |
| `—` | `—` | `true` |
| `7` | `—` | `false` |

<details>
<summary>Повна реалізація на C#</summary>

```csharp
using System;
using System.Collections.Generic;

Console.WriteLine(SameTree(new Node(1, new Node(2), new Node(3)), new Node(1, new Node(2), new Node(3))));
Console.WriteLine(SameTree(new Node(1, new Node(2)), new Node(1, null, new Node(2))));
Console.WriteLine(SameTree(new Node(1, new Node(2), new Node(3)), new Node(1, new Node(2), new Node(4))));
Console.WriteLine(SameTree(null, null));
Console.WriteLine(SameTree(new Node(7), null));

static bool SameTree(Node? a, Node? b)
{
    if (a is null || b is null)
    {
        return a is null && b is null;
    }
    return a.Value == b.Value
        && SameTree(a.Left, b.Left)
        && SameTree(a.Right, b.Right);
}

public sealed class Node(int value, Node? left = null, Node? right = null)
{
    public int Value { get; } = value;
    public Node? Left { get; set; } = left;
    public Node? Right { get; set; } = right;
}
```

**Очікуваний вивід:**

```text
True
False
False
True
False
```

</details>

## Завдання 3. Сума ключів у діапазоні BST

Дано коректне BST з різними цілими ключами. Знайдіть суму ключів у включному діапазоні `[low, high]`, де `low ≤ high`. Для прикладів використайте дерево `8(3(1, 6), 10(—, 14))`.

**Вимоги:** використайте порядок BST: якщо ключ менший за `low`, його ліве піддерево можна пропустити; якщо більший за `high` — праве. Суму зберігайте в `long`.

| Діапазон | Ключі, що входять | Сума |
|---|---|---|
| `[4, 10]` | `6, 8, 10` | `24` |
| `[1, 3]` | `1, 3` | `4` |
| `[8, 8]` | `8` | `8` |
| `[11, 13]` | Немає | `0` |

Для порожнього дерева результат завжди `0`.

<details>
<summary>Повна реалізація на C#</summary>

```csharp
using System;
using System.Collections.Generic;

var root = new Node(8, new Node(3, new Node(1), new Node(6)), new Node(10, null, new Node(14)));
foreach (var (low, high) in new[] { (4, 10), (1, 3), (8, 8), (11, 13) })
{
    Console.WriteLine(RangeSum(root, low, high));
}
Console.WriteLine(RangeSum(null, 1, 10));

static long RangeSum(Node? root, int low, int high)
{
    if (root is null)
    {
        return 0;
    }
    if (root.Value < low)
    {
        return RangeSum(root.Right, low, high);
    }
    if (root.Value > high)
    {
        return RangeSum(root.Left, low, high);
    }
    return (long)root.Value + RangeSum(root.Left, low, high) + RangeSum(root.Right, low, high);
}

public sealed class Node(int value, Node? left = null, Node? right = null)
{
    public int Value { get; } = value;
    public Node? Left { get; set; } = left;
    public Node? Right { get; set; } = right;
}
```

**Очікуваний вивід:**

```text
24
4
8
0
0
```

</details>

## Завдання 4. Сума вздовж шляху до листка

Метод `HasPathSum(root, target)` перевіряє, чи існує шлях **від кореня до листка**, сума значень якого дорівнює `target`. Зупинка у внутрішньому вузлі не зараховується.

**Вимоги:** на кожному кроці віднімайте значення вузла від залишку суми. Для прикладів використайте дерево `5(4(1, —), 8(—, 2))`.

| target | Результат | Пояснення |
|---|---|---|
| `10` | `true` | `5 → 4 → 1` |
| `15` | `true` | `5 → 8 → 2` |
| `9` | `false` | `5 → 4` не закінчується листком |
| `0` | `false` | Такого шляху немає |

Для порожнього дерева відповідь `false`, навіть якщо `target = 0`. Для єдиного вузла `7` і `target = 7` відповідь `true`.

<details>
<summary>Повна реалізація на C#</summary>

```csharp
using System;
using System.Collections.Generic;

var root = new Node(5, new Node(4, new Node(1)), new Node(8, null, new Node(2)));
foreach (int target in new[] { 10, 15, 9, 0 })
{
    Console.WriteLine(HasPathSum(root, target));
}
Console.WriteLine(HasPathSum(null, 0));
Console.WriteLine(HasPathSum(new Node(7), 7));

static bool HasPathSum(Node? root, long target)
{
    if (root is null)
    {
        return false;
    }
    long rest = target - root.Value;
    if (root.Left is null && root.Right is null)
    {
        return rest == 0;
    }
    return HasPathSum(root.Left, rest) || HasPathSum(root.Right, rest);
}

public sealed class Node(int value, Node? left = null, Node? right = null)
{
    public int Value { get; } = value;
    public Node? Left { get; set; } = left;
    public Node? Right { get; set; } = right;
}
```

**Очікуваний вивід:**

```text
True
True
False
False
False
True
```

</details>

## Завдання 5. Сума лише лівих листків

Додайте значення листків, які є саме лівими дітьми своїх батьків. Корінь без дітей не вважається лівим листком. Для порожнього дерева сума `0`; використайте `long`.

<details>
<summary>Повна реалізація на C#</summary>

```csharp
using System;
using System.Collections.Generic;

var root = new Node(5, new Node(2), new Node(8, new Node(6), new Node(9)));
Console.WriteLine(LeftLeafSum(root));
Console.WriteLine(LeftLeafSum(new Node(7)));
Console.WriteLine(LeftLeafSum(null));

static long LeftLeafSum(Node? root)
{
    if (root is null) return 0;
    long sum = 0;
    if (root.Left is not null && root.Left.Left is null && root.Left.Right is null)
        sum += root.Left.Value;
    else sum += LeftLeafSum(root.Left);
    return sum + LeftLeafSum(root.Right);
}

public sealed class Node(int value, Node? left = null, Node? right = null)
{
    public int Value { get; } = value;
    public Node? Left { get; set; } = left;
    public Node? Right { get; set; } = right;
}
```

**Очікуваний вивід:**

```text
8
0
0
```

</details>

## Завдання 6. Симетрія відносно кореня

Перевірте, чи ліве та праве піддерева є дзеркальними за структурою і значеннями. Порівнюйте зовнішніх і внутрішніх дітей попарно. Порожнє дерево вважайте симетричним.

<details>
<summary>Повна реалізація на C#</summary>

```csharp
using System;
using System.Collections.Generic;

var symmetric = new Node(1, new Node(2, new Node(3), new Node(4)), new Node(2, new Node(4), new Node(3)));
var asymmetric = new Node(1, new Node(2, new Node(3)), new Node(2, new Node(3)));
Console.WriteLine(IsSymmetric(symmetric));
Console.WriteLine(IsSymmetric(asymmetric));
Console.WriteLine(IsSymmetric(null));

static bool IsSymmetric(Node? root) => root is null || Mirrored(root.Left, root.Right);
static bool Mirrored(Node? a, Node? b)
{
    if (a is null || b is null) return a is null && b is null;
    return a.Value == b.Value && Mirrored(a.Left, b.Right) && Mirrored(a.Right, b.Left);
}

public sealed class Node(int value, Node? left = null, Node? right = null)
{
    public int Value { get; } = value;
    public Node? Left { get; set; } = left;
    public Node? Right { get; set; } = right;
}
```

**Очікуваний вивід:**

```text
True
False
True
```

</details>

## Завдання 7. Прибрати нульові листки

Видаліть усі листки зі значенням `0`. Якщо їхній нульовий батько після цього теж стає листком, видаліть і його. Обробляйте дітей перед батьком; поверніть новий корінь, який може бути `null`.

<details>
<summary>Повна реалізація на C#</summary>

```csharp
using System;
using System.Collections.Generic;

var root = new Node(1, new Node(0, new Node(0)), new Node(2));
Node? result = Prune(root);
Console.WriteLine($"Root={result?.Value}, Left={result?.Left?.Value.ToString() ?? "NONE"}, Right={result?.Right?.Value}");
Console.WriteLine(Prune(new Node(0)) is null);
Console.WriteLine(Prune(null) is null);

static Node? Prune(Node? root)
{
    if (root is null) return null;
    root.Left = Prune(root.Left);
    root.Right = Prune(root.Right);
    return root.Value == 0 && root.Left is null && root.Right is null ? null : root;
}

public sealed class Node(int value, Node? left = null, Node? right = null)
{
    public int Value { get; } = value;
    public Node? Left { get; set; } = left;
    public Node? Right { get; set; } = right;
}
```

**Очікуваний вивід:**

```text
Root=1, Left=NONE, Right=2
True
True
```

</details>

## Завдання 8. Обчислити дерево виразу

Листок дерева містить ціле число, внутрішній вузол — оператор `+` або `*` і рівно двох дітей. Рекурсивно обчисліть результат. Дерева коректні, переповнення немає; парсер текстових виразів не потрібний.

<details>
<summary>Повна реалізація на C#</summary>

```csharp
using System;
using System.Collections.Generic;

var expression = new Expr("*", new Expr("+", new Expr("2"), new Expr("3")), new Expr("4"));
Console.WriteLine(Evaluate(expression));
Console.WriteLine(Evaluate(new Expr("7")));

static int Evaluate(Expr node)
{
    if (node.Left is null && node.Right is null) return int.Parse(node.Token);
    int left = Evaluate(node.Left!);
    int right = Evaluate(node.Right!);
    return node.Token switch
    {
        "+" => left + right,
        "*" => left * right,
        _ => throw new ArgumentException("Невідомий оператор")
    };
}

public sealed record Expr(string Token, Expr? Left = null, Expr? Right = null);
```

**Очікуваний вивід:**

```text
20
7
```

</details>

## Завдання 9. Усі шляхи до листків

Поверніть шляхи від кореня до кожного листка у вигляді рядків із роздільником `->`. Обробляйте ліве піддерево перед правим. Для порожнього дерева список шляхів порожній.

<details>
<summary>Повна реалізація на C#</summary>

```csharp
using System;
using System.Collections.Generic;

var root = new Node(1, new Node(2, null, new Node(5)), new Node(3));
foreach (string path in Paths(root, "")) Console.WriteLine(path);
Console.WriteLine($"Empty={Paths(null, "").Count}");

static List<string> Paths(Node? root, string prefix)
{
    var result = new List<string>();
    if (root is null) return result;
    string path = prefix.Length == 0 ? root.Value.ToString() : prefix + "->" + root.Value;
    if (root.Left is null && root.Right is null) result.Add(path);
    else
    {
        result.AddRange(Paths(root.Left, path));
        result.AddRange(Paths(root.Right, path));
    }
    return result;
}

public sealed class Node(int value, Node? left = null, Node? right = null)
{
    public int Value { get; } = value;
    public Node? Left { get; set; } = left;
    public Node? Right { get; set; } = right;
}
```

**Очікуваний вивід:**

```text
1->2->5
1->3
Empty=0
```

</details>

## Завдання 10. Додати два дерева

Побудуйте нове дерево: значення в однакових позиціях додаються, а відсутній вузол дає внесок `0`. Якщо в обох дерев у позиції порожньо, нового вузла немає. Створюйте нові вузли; вхідні дерева не змінюйте. Значення невеликі.

<details>
<summary>Повна реалізація на C#</summary>

```csharp
using System;
using System.Collections.Generic;

var first = new Node(1, new Node(2));
var second = new Node(4, null, new Node(7));
Node? result = AddTrees(first, second);
Console.WriteLine($"{result?.Value}: {result?.Left?.Value}, {result?.Right?.Value}");
Console.WriteLine($"Original={first.Value}, NewNode={!ReferenceEquals(first, result)}");
Console.WriteLine(AddTrees(null, null) is null);

static Node? AddTrees(Node? a, Node? b)
{
    if (a is null && b is null) return null;
    return new Node((a?.Value ?? 0) + (b?.Value ?? 0),
        AddTrees(a?.Left, b?.Left), AddTrees(a?.Right, b?.Right));
}

public sealed class Node(int value, Node? left = null, Node? right = null)
{
    public int Value { get; } = value;
    public Node? Left { get; set; } = left;
    public Node? Right { get; set; } = right;
}
```

**Очікуваний вивід:**

```text
5: 2, 7
Original=1, NewNode=True
True
```

</details>

## Завдання 11. Спільний предок двох ключів BST

У BST з різними ключами знайдіть найнижчого спільного предка двох заданих ключів. Обидва ключі гарантовано є в дереві; вузол може бути предком самого себе. Якщо обидва ключі менші за поточний — ідіть ліворуч, якщо більші — праворуч.

<details>
<summary>Повна реалізація на C#</summary>

```csharp
using System;
using System.Collections.Generic;

var root = new Node(6, new Node(2, new Node(1), new Node(4)), new Node(8, new Node(7), new Node(9)));
Console.WriteLine(CommonAncestor(root, 1, 4));
Console.WriteLine(CommonAncestor(root, 1, 9));
Console.WriteLine(CommonAncestor(root, 8, 9));

static int CommonAncestor(Node root, int a, int b)
{
    Node? current = root;
    while (current is not null)
    {
        if (a < current.Value && b < current.Value) current = current.Left;
        else if (a > current.Value && b > current.Value) current = current.Right;
        else return current.Value;
    }
    throw new ArgumentException("Ключів немає в дереві");
}

public sealed class Node(int value, Node? left = null, Node? right = null)
{
    public int Value { get; } = value;
    public Node? Left { get; set; } = left;
    public Node? Right { get; set; } = right;
}
```

**Очікуваний вивід:**

```text
2
6
8
```

</details>

## Завдання 12. Порядок батько-дитина у мін-купі

Перевірте лише властивість порядку: кожен батько не більший за кожну наявну дитину. Форму повного дерева в цій вправі не перевіряйте. Рівні значення дозволені; порожнє дерево задовольняє умову.

<details>
<summary>Повна реалізація на C#</summary>

```csharp
using System;
using System.Collections.Generic;

Console.WriteLine(HasHeapOrder(new Node(1, new Node(3), new Node(2))));
Console.WriteLine(HasHeapOrder(new Node(2, new Node(1), new Node(3))));
Console.WriteLine(HasHeapOrder(new Node(2, new Node(2))));
Console.WriteLine(HasHeapOrder(null));

static bool HasHeapOrder(Node? root)
{
    if (root is null) return true;
    if (root.Left is not null && root.Left.Value < root.Value) return false;
    if (root.Right is not null && root.Right.Value < root.Value) return false;
    return HasHeapOrder(root.Left) && HasHeapOrder(root.Right);
}

public sealed class Node(int value, Node? left = null, Node? right = null)
{
    public int Value { get; } = value;
    public Node? Left { get; set; } = left;
    public Node? Right { get; set; } = right;
}
```

**Очікуваний вивід:**

```text
True
False
True
True
```

</details>

## Завдання 13. Висота дерева у вузлах

Рекурсивно знайдіть висоту дерева як найбільшу кількість вузлів на шляху від кореня до листка. Висота порожнього дерева — `0`, листка — `1`; глибина заданих дерев не перевищує `100`.

**Вимоги:** для непорожнього вузла поверніть `1 + Math.Max(висота лівого, висота правого)`. Дерево не змінюйте. Перевірте дерево з однією довгою гілкою.

<details>
<summary>Повна реалізація на C#</summary>

```csharp
using System;

var root = new Node(4, new Node(2), new Node(7, new Node(6), null));
Console.WriteLine(Height(root));
Console.WriteLine(Height(new Node(1, null, new Node(2, null, new Node(3)))));
Console.WriteLine(Height(new Node(9)));
Console.WriteLine(Height(null));

static int Height(Node? node)
{
    if (node is null) return 0;
    return 1 + Math.Max(Height(node.Left), Height(node.Right));
}

public sealed class Node(int value, Node? left = null, Node? right = null)
{
    public int Value = value;
    public Node? Left = left;
    public Node? Right = right;
}
```

**Очікуваний вивід:**

```text
3
3
1
0
```

</details>

## Завдання 14. k-й найменший ключ BST

У бінарному дереві пошуку всі ключі різні. Знайдіть `k`-й найменший ключ, рахуючи від `1`, або поверніть `null`, якщо `k ≤ 0` чи вузлів менше за `k`.

**Вимоги:** виконайте ітеративний inorder-обхід через `Stack<Node>` і зупиніться на потрібному вузлі. Не збирайте всі ключі в масив і не сортуйте їх. Дерево не змінюйте.

<details>
<summary>Повна реалізація на C#</summary>

```csharp
using System;
using System.Collections.Generic;

var root = new Node(5, new Node(2, new Node(1), new Node(4)), new Node(8));
foreach (int k in new[] { 1, 3, 5, 6, 0 })
    Console.WriteLine(KthSmallest(root, k)?.ToString() ?? "NONE");
Console.WriteLine(KthSmallest(null, 1)?.ToString() ?? "NONE");

static int? KthSmallest(Node? root, int k)
{
    if (k <= 0) return null;
    var stack = new Stack<Node>();
    Node? current = root;
    while (current is not null || stack.Count > 0)
    {
        while (current is not null)
        {
            stack.Push(current);
            current = current.Left;
        }
        Node node = stack.Pop();
        if (--k == 0) return node.Value;
        current = node.Right;
    }
    return null;
}

public sealed class Node(int value, Node? left = null, Node? right = null)
{
    public int Value = value;
    public Node? Left = left;
    public Node? Right = right;
}
```

**Очікуваний вивід:**

```text
1
4
8
NONE
NONE
NONE
```

</details>

## Завдання 15. Окремий рядок для кожного рівня

Поверніть список рівнів бінарного дерева. На кожному рівні ключі мають іти зліва направо. Для порожнього дерева поверніть порожній список; повторні ключі дозволені.

**Вимоги:** використайте `Queue<Node>`. Перед обробкою рівня запам’ятайте кількість вузлів у черзі й обробіть рівно стільки вузлів; їхніх дітей додайте в хвіст. Кожен вузол відвідайте один раз.

<details>
<summary>Повна реалізація на C#</summary>

```csharp
using System;
using System.Collections.Generic;

var root = new Node(4, new Node(2, null, new Node(3)), new Node(7, new Node(6), null));
foreach (List<int> level in Levels(root))
    Console.WriteLine($"[{string.Join(", ", level)}]");
foreach (List<int> level in Levels(new Node(9)))
    Console.WriteLine($"[{string.Join(", ", level)}]");
Console.WriteLine($"Empty levels={Levels(null).Count}");

static List<List<int>> Levels(Node? root)
{
    var result = new List<List<int>>();
    if (root is null) return result;
    var queue = new Queue<Node>();
    queue.Enqueue(root);
    while (queue.Count > 0)
    {
        int count = queue.Count;
        var level = new List<int>();
        for (int i = 0; i < count; i++)
        {
            Node node = queue.Dequeue();
            level.Add(node.Value);
            if (node.Left is not null) queue.Enqueue(node.Left);
            if (node.Right is not null) queue.Enqueue(node.Right);
        }
        result.Add(level);
    }
    return result;
}

public sealed class Node(int value, Node? left = null, Node? right = null)
{
    public int Value = value;
    public Node? Left = left;
    public Node? Right = right;
}
```

**Очікуваний вивід:**

```text
[4]
[2, 7]
[3, 6]
[9]
Empty levels=0
```

</details>

## Завдання 16. DFS — три обходи в глибину

Реалізуйте обхід бінарного дерева в глибину (**DFS**) у трьох порядках:

- **Прямий (preorder):** вузол → ліве піддерево → праве піддерево.
- **Симетричний (inorder):** ліве піддерево → вузол → праве піддерево.
- **Зворотний (postorder):** ліве піддерево → праве піддерево → вузол.

**Вхідні дані:** корінь довільного бінарного дерева `Node? root`. Значення — цілі числа, повтори дозволені. Дерево створіть вручну; парсер і читання з консолі не потрібні.

**Вихідні дані:** три списки значень у зазначених порядках. Під час друку кожен список займає окремий рядок. Для порожнього дерева кожен список порожній і друкується як `[]`.

**Вимоги:** дерево не змінюйте; кожен обхід має відвідати кожен вузол рівно один раз. Використайте рекурсію. Час одного обходу — `O(n)`, додаткова пам'ять без списку результату — `O(h)`, де `h` — висота дерева.

| Вхідне дерево | Прямий обхід | Симетричний обхід | Зворотний обхід |
|---|---|---|---|
| `1(2(4, 5(7, —)), 3(—, 6))` | `1 2 4 5 7 3 6` | `4 2 7 5 1 3 6` | `4 7 5 2 6 3 1` |
| `9` | `9` | `9` | `9` |
| `—` | `[]` | `[]` | `[]` |

**Самостійно:** реалізуйте прямий обхід через `Stack<Node>`. Поміркуйте, яку дитину треба покласти у стек першою, щоб відвідати ліву раніше за праву.

<details>
<summary>Повна реалізація на C#</summary>

```csharp
using System;
using System.Collections.Generic;

Node?[] examples =
{
    new Node(1, new Node(2, new Node(4), new Node(5, new Node(7))),
        new Node(3, null, new Node(6))),
    new Node(9),
    null
};
foreach (Node? root in examples)
{
    var (preorder, inorder, postorder) = Dfs(root);
    Print(preorder);
    Print(inorder);
    Print(postorder);
}

static (List<int> Preorder, List<int> Inorder, List<int> Postorder) Dfs(Node? root)
{
    var preorder = new List<int>();
    var inorder = new List<int>();
    var postorder = new List<int>();
    Visit(root);
    return (preorder, inorder, postorder);

    void Visit(Node? node)
    {
        if (node is null) return;
        preorder.Add(node.Value);
        Visit(node.Left);
        inorder.Add(node.Value);
        Visit(node.Right);
        postorder.Add(node.Value);
    }
}

static void Print(List<int> values) =>
    Console.WriteLine(values.Count == 0 ? "[]" : string.Join(" ", values));

public sealed class Node(int value, Node? left = null, Node? right = null)
{
    public int Value { get; } = value;
    public Node? Left { get; } = left;
    public Node? Right { get; } = right;
}
```

**Очікуваний вивід:**

```text
1 2 4 5 7 3 6
4 2 7 5 1 3 6
4 7 5 2 6 3 1
9
9
9
[]
[]
[]
```

</details>

## Завдання 17. BFS — обхід у ширину

Реалізуйте обхід бінарного дерева в ширину (**BFS**): відвідуйте вузли рівень за рівнем, на кожному рівні — зліва направо. На відміну від завдання 15, поверніть один плоский список без поділу на рівні.

**Вхідні дані:** корінь довільного бінарного дерева `Node? root`. Значення — цілі числа, повтори дозволені. Дерево створіть вручну; парсер і читання з консолі не потрібні.

**Вихідні дані:** список значень у порядку BFS, надрукований в одному рядку через пробіл. Для порожнього дерева виведіть `[]`.

**Вимоги:** використайте `Queue<Node>`, додавайте ліву дитину перед правою. Не додавайте `null` у чергу та не змінюйте дерево. Час — `O(n)`, додаткова пам'ять без списку результату — `O(w)`, де `w` — найбільша кількість вузлів на одному рівні.

| Вхідне дерево | Вихідні дані |
|---|---|
| `1(2(4, 5(7, —)), 3(—, 6))` | `1 2 3 4 5 6 7` |
| `9` | `9` |
| `1(—, 2(—, 3))` | `1 2 3` |
| `—` | `[]` |

**Самостійно:** порівняйте результат із прямим DFS із завдання 16. Поясніть, чому BFS відвідує вузол `3` раніше за `4`, а DFS — пізніше.

<details>
<summary>Повна реалізація на C#</summary>

```csharp
using System;
using System.Collections.Generic;

Node?[] examples =
{
    new Node(1, new Node(2, new Node(4), new Node(5, new Node(7))),
        new Node(3, null, new Node(6))),
    new Node(9),
    new Node(1, null, new Node(2, null, new Node(3))),
    null
};
foreach (Node? root in examples)
{
    List<int> values = Bfs(root);
    Console.WriteLine(values.Count == 0 ? "[]" : string.Join(" ", values));
}

static List<int> Bfs(Node? root)
{
    var result = new List<int>();
    if (root is null) return result;
    var queue = new Queue<Node>();
    queue.Enqueue(root);
    while (queue.Count > 0)
    {
        Node node = queue.Dequeue();
        result.Add(node.Value);
        if (node.Left is not null) queue.Enqueue(node.Left);
        if (node.Right is not null) queue.Enqueue(node.Right);
    }
    return result;
}

public sealed class Node(int value, Node? left = null, Node? right = null)
{
    public int Value { get; } = value;
    public Node? Left { get; } = left;
    public Node? Right { get; } = right;
}
```

**Очікуваний вивід:**

```text
1 2 3 4 5 6 7
9
1 2 3
[]
```

</details>

## Завдання 18. Вставка в AVL-дерево

Почніть із порожнього AVL-дерева та послідовно вставте задані ключі. Після кожної вставки відновіть баланс за допомогою поворотів. Повторний ключ ігноруйте.

**Вхідні дані:** масив цілих чисел `int[] keys` у порядку вставки. Порожній масив дозволений.

**Вихідні дані:** кінцева структура дерева в записі `v(left, right)` та його висота у вузлах. Відсутню дитину позначайте `—`, листок — лише його ключем. Для порожнього дерева результат — `—`, висота `0`.

**Вимоги:** реалізуйте `Insert(root, key)`, лівий і правий повороти. У вузлі зберігайте `Height`: для `null` висота `0`, для листка — `1`. Фактор балансу — `height(left) - height(right)`; у кожному вузлі він має бути від `−1` до `1`. Обробіть усі чотири випадки: LL, RR, LR, RL. Після повороту оновлюйте висоту колишнього кореня раніше за висоту нового. Вставка — `O(log n)`; видалення в цьому завданні не потрібне.

| Вхідний масив | Випадок балансування | Кінцеве дерево | Висота |
|---|---|---|---|
| `[30, 20, 10]` | LL | `20(10, 30)` | `2` |
| `[10, 20, 30]` | RR | `20(10, 30)` | `2` |
| `[30, 10, 20]` | LR | `20(10, 30)` | `2` |
| `[10, 30, 20]` | RL | `20(10, 30)` | `2` |
| `[10, 20, 30, 40, 50, 25]` | Кілька балансувань | `30(20(10, 25), 40(—, 50))` | `3` |
| `[5, 5, 5]` | Повтори ігноруються | `5` | `1` |
| `[]` | Вставок немає | `—` | `0` |

**Самостійно:** для кожного з перших чотирьох прикладів намалюйте дерево перед балансуванням і після нього. Переконайтеся, що симетричний обхід зберігає відсортований порядок.

<details>
<summary>Повна реалізація на C#</summary>

```csharp
using System;

int[][] examples =
{
    new[] { 30, 20, 10 }, new[] { 10, 20, 30 },
    new[] { 30, 10, 20 }, new[] { 10, 30, 20 },
    new[] { 10, 20, 30, 40, 50, 25 }, new[] { 5, 5, 5 },
    Array.Empty<int>()
};
foreach (int[] keys in examples)
{
    Node? root = null;
    foreach (int key in keys) root = Insert(root, key);
    Console.WriteLine($"{Describe(root)}; висота={Height(root)}");
}

static int Height(Node? node) => node?.Height ?? 0;
static int Balance(Node node) => Height(node.Left) - Height(node.Right);
static void UpdateHeight(Node node) =>
    node.Height = 1 + Math.Max(Height(node.Left), Height(node.Right));

static Node RotateRight(Node root)
{
    Node next = root.Left!;
    root.Left = next.Right;
    next.Right = root;
    UpdateHeight(root);
    UpdateHeight(next);
    return next;
}

static Node RotateLeft(Node root)
{
    Node next = root.Right!;
    root.Right = next.Left;
    next.Left = root;
    UpdateHeight(root);
    UpdateHeight(next);
    return next;
}

static Node Insert(Node? root, int key)
{
    if (root is null) return new Node(key);
    if (key < root.Value) root.Left = Insert(root.Left, key);
    else if (key > root.Value) root.Right = Insert(root.Right, key);
    else return root;

    UpdateHeight(root);
    int balance = Balance(root);
    if (balance > 1)
    {
        if (Balance(root.Left!) < 0) root.Left = RotateLeft(root.Left!);
        return RotateRight(root);
    }
    if (balance < -1)
    {
        if (Balance(root.Right!) > 0) root.Right = RotateRight(root.Right!);
        return RotateLeft(root);
    }
    return root;
}

static string Describe(Node? root)
{
    if (root is null) return "—";
    if (root.Left is null && root.Right is null) return root.Value.ToString();
    return $"{root.Value}({Describe(root.Left)}, {Describe(root.Right)})";
}

public sealed class Node(int value)
{
    public int Value { get; } = value;
    public int Height { get; set; } = 1;
    public Node? Left { get; set; }
    public Node? Right { get; set; }
}
```

**Очікуваний вивід:**

```text
20(10, 30); висота=2
20(10, 30); висота=2
20(10, 30); висота=2
20(10, 30); висота=2
30(20(10, 25), 40(—, 50)); висота=3
5; висота=1
—; висота=0
```

</details>

## Завдання 19. Перевірка червоно-чорного дерева

Реалізуйте `IsRedBlack(root)`, що перевіряє, чи задане дерево є коректним червоно-чорним деревом пошуку з унікальними ключами. Вставку, видалення й балансування реалізовувати не потрібно.

**Вхідні дані:** корінь `Node? root`. Кожен вузол має цілий ключ, колір `Red` або `Black` та посилання на дітей. У прикладах `R` означає червоний, `B` — чорний. `null` — чорний лист-заглушка `NIL`. Дерево створіть вручну; циклів і спільних вузлів між піддеревами немає.

**Вихідні дані:** `True`, якщо виконано всі наведені нижче умови, інакше `False`. Порожнє дерево вважайте коректним.

**Вимоги:** перевірте, що:

1. Усі ключі лівого піддерева менші за ключ вузла, а правого — більші; повтори заборонені.
2. Корінь чорний, кожен вузол має один із двох дозволених кольорів, усі `NIL` чорні.
3. Червоний вузол не має червоних дітей.
4. Для кожного вузла всі шляхи від нього до `NIL` містять однакову кількість чорних вузлів.

Для рекурсивної перевірки рахуйте чорні вузли **включно з поточним вузлом і кінцевим `NIL`**: значення для `null` дорівнює `1`. Це локальна домовленість для обчислень. Передавайте допустимі межі ключів вниз по дереву, а кількість чорних вузлів повертайте вгору. Перевірка — `O(n)` часу та `O(h)` пам'яті; повторно обходити піддерева для підрахунку не потрібно.

| Вхідне дерево | Результат | Пояснення |
|---|---|---|
| `10B(5R, 15R)` | `True` | Порядок ключів, кольори й кількість чорних вузлів коректні |
| `10R(5B, 15B)` | `False` | Корінь червоний |
| `10B(5R(2R, —), 15R)` | `False` | Два червоні вузли поспіль |
| `10B(5B, —)` | `False` | Різна кількість чорних вузлів на шляхах до `NIL` |
| `10B(5B(—, 12R), 15B)` | `False` | `12` у лівому піддереві кореня порушує порядок BST |
| `10B(10R, 15R)` | `False` | Повторний ключ |
| `7B` | `True` | Чорний корінь без дітей |
| `—` | `True` | Порожнє дерево |

**Самостійно:** змініть колір вузла `5` у першому прикладі на чорний. Поясніть, чому дерево перестане бути коректним, хоча червоних сусідів у ньому не з'явиться.

<details>
<summary>Повна реалізація на C#</summary>

```csharp
using System;

Node?[] examples =
{
    new Node(10, Color.Black, new Node(5, Color.Red), new Node(15, Color.Red)),
    new Node(10, Color.Red, new Node(5, Color.Black), new Node(15, Color.Black)),
    new Node(10, Color.Black, new Node(5, Color.Red, new Node(2, Color.Red)),
        new Node(15, Color.Red)),
    new Node(10, Color.Black, new Node(5, Color.Black)),
    new Node(10, Color.Black, new Node(5, Color.Black, null, new Node(12, Color.Red)),
        new Node(15, Color.Black)),
    new Node(10, Color.Black, new Node(10, Color.Red), new Node(15, Color.Red)),
    new Node(7, Color.Black),
    null
};
foreach (Node? root in examples) Console.WriteLine(IsRedBlack(root));

static bool IsRedBlack(Node? root)
{
    if (root is null) return true;
    return root.Color == Color.Black && Check(root, long.MinValue, long.MaxValue) >= 0;
}

// -1 означає порушення; інакше повертаємо кількість чорних вузлів до NIL.
static int Check(Node? node, long lower, long upper)
{
    if (node is null) return 1;
    if (node.Value <= lower || node.Value >= upper) return -1;
    if (node.Color != Color.Red && node.Color != Color.Black) return -1;
    if (node.Color == Color.Red &&
        (node.Left?.Color == Color.Red || node.Right?.Color == Color.Red)) return -1;

    int left = Check(node.Left, lower, node.Value);
    if (left < 0) return -1;
    int right = Check(node.Right, node.Value, upper);
    if (right < 0 || left != right) return -1;
    return left + (node.Color == Color.Black ? 1 : 0);
}

public enum Color { Red, Black }

public sealed class Node(int value, Color color, Node? left = null, Node? right = null)
{
    public int Value { get; } = value;
    public Color Color { get; } = color;
    public Node? Left { get; } = left;
    public Node? Right { get; } = right;
}
```

**Очікуваний вивід:**

```text
True
False
False
False
False
False
True
True
```

</details>
