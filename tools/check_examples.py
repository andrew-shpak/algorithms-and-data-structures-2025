#!/usr/bin/env python3
"""Compile and run the code blocks of the course and compare their output.

Every ```csharp block is compiled as a separate C# 14 / .NET 10 console
program (ImplicitUsings and Nullable enabled, as in `dotnet new console`).
Blocks with a top-level entry point are run, and their output is compared
with the ```text (or untagged) block that follows the code.
With --cpp, ```cpp blocks that define main() are built with a C++20
compiler and checked the same way.

Usage (from the repository root):
    python3 tools/check_examples.py              # all C# blocks
    python3 tools/check_examples.py Lecture-9    # only paths containing "Lecture-9"
    python3 tools/check_examples.py --cpp        # C# and C++ blocks

Only the Python standard library and an installed .NET 10 SDK are required.
The script calls the SDK's Roslyn compiler directly, so checking all ~700
blocks takes about a minute instead of one `dotnet run` per block.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
TIMEOUT_SECONDS = 30

IMPLICIT_USINGS = """global using global::System;
global using global::System.Collections.Generic;
global using global::System.IO;
global using global::System.Linq;
global using global::System.Net.Http;
global using global::System.Threading;
global using global::System.Threading.Tasks;
"""

# A block whose first lines contain one of these markers is a deliberate
# compile-error demo, an API excerpt or a template for another project.
NOT_A_PROGRAM = ("НЕ КОМПІЛЮЄТЬСЯ", "не програма", "❌")

# Blocks that are fragments of an exercise statement (first code line).
FRAGMENTS = (
    "static int Height(TreeNode? n)",
)

# Output that legitimately differs between runs or machines: a data race,
# the build output path, std::hash values. A block containing one of these
# markers is compiled and run, but its output is not compared. Timings are
# written as … or labelled approximate in the text and are handled apart.
NONDETERMINISTIC = (
    "var unsafeQueue = new Queue<int>();",
    "string relative = ",
    "hash<string> hasher;",
)

# Errors meaning the block is a member excerpt (a method or fields taken
# out of a class), not a program.
EXCERPT_ERRORS = ("error CS0106", "error CS0116")

# Code blocks followed by a text block that illustrates the code (a call
# stack, a table) rather than showing what it prints (first code line).
ILLUSTRATED = (
    "// НЕ хвостова: після виклику ще треба помножити на n",
)

APPROXIMATE_LABEL = re.compile(r"(?i)орієнтовн|час залежить")
FENCE_OPEN = re.compile(r"^(\s*)```(\w*)\s*$")
FENCE_CLOSE = re.compile(r"^\s*```\s*$")
OUTPUT_HEADING = re.compile(r"(?i)запуск|вивід|результат")


@dataclass
class Block:
    path: Path
    line: int
    lang: str
    code: str
    expected: list[str] | None
    label: str

    @property
    def where(self) -> str:
        return f"{self.path.relative_to(REPO)}:{self.line}"

    @property
    def head(self) -> str:
        return "\n".join(self.code.splitlines()[:3])


def extract(path: Path) -> list[Block]:
    lines = path.read_text(encoding="utf-8").split("\n")
    blocks: list[Block] = []
    i = 0
    while i < len(lines):
        match = FENCE_OPEN.match(lines[i])
        if not match or match.group(2) not in ("csharp", "cpp"):
            i += 1
            continue
        indent, lang = match.group(1), match.group(2)
        start = i + 1
        end = start
        while end < len(lines) and not FENCE_CLOSE.match(lines[end]):
            end += 1
        code = "\n".join(l[len(indent):] if l.startswith(indent) else l for l in lines[start:end])
        expected, label = find_output(lines, end)
        blocks.append(Block(path, start + 1, lang, code + "\n", expected, label))
        i = end + 1
    return blocks


def find_output(lines: list[str], close: int) -> tuple[list[str] | None, str]:
    k = close + 1
    while k < len(lines) and k < close + 8:
        match = FENCE_OPEN.match(lines[k])
        if match and match.group(2) in ("", "text", "console"):
            end = k + 1
            while end < len(lines) and not FENCE_CLOSE.match(lines[end]):
                end += 1
            return lines[k + 1:end], "\n".join(lines[close + 1:k])
        if match or (lines[k].startswith("#") and not OUTPUT_HEADING.search(lines[k])):
            break
        k += 1
    return None, ""


def normalize(text: str | list[str]) -> list[str]:
    rows = text if isinstance(text, list) else text.split("\n")
    rows = [row.rstrip() for row in rows]
    while rows and not rows[0]:
        rows.pop(0)
    while rows and not rows[-1]:
        rows.pop()
    return rows


class DotNet:
    def __init__(self) -> None:
        dotnet = shutil.which("dotnet")
        if dotnet is None:
            sys.exit("dotnet was not found on PATH; install the .NET 10 SDK")
        self.dotnet = dotnet
        sdks = self._list("--list-sdks")
        runtimes = [r for r in self._list("--list-runtimes") if r[0] == "Microsoft.NETCore.App"]
        sdk = self._pick(sdks, "SDK")
        runtime = self._pick([(v, p) for _, v, p in runtimes], "runtime")
        self.csc = Path(sdk[1]) / sdk[0] / "Roslyn" / "bincore" / "csc.dll"
        root = Path(runtime[1]).parent.parent
        ref_dirs = sorted((root / "packs" / "Microsoft.NETCore.App.Ref").glob("10.*/ref/net10.0"))
        if not ref_dirs:
            sys.exit("Microsoft.NETCore.App.Ref 10.x was not found next to the .NET 10 runtime")
        self.references = [f"-r:{dll}" for dll in sorted(ref_dirs[-1].glob("*.dll"))]
        self.runtime_version = runtime[0]

    def _list(self, flag: str) -> list:
        output = subprocess.run([self.dotnet, flag], capture_output=True, text=True, check=True).stdout
        rows = []
        for row in output.splitlines():
            match = re.match(r"^(?:(\S+) )?(\S+) \[(.+)\]$", row.strip())
            if match:
                rows.append((match.group(1), match.group(2), match.group(3)) if match.group(1) else (match.group(2), match.group(3)))
        return rows

    @staticmethod
    def _pick(rows: list, what: str) -> tuple[str, str]:
        tens = [row for row in rows if row[0].startswith("10.")]
        if not tens:
            sys.exit(f"No .NET 10 {what} found; install the .NET 10 SDK")
        return max(tens, key=lambda row: [int(p) if p.isdigit() else -1 for p in re.split(r"[.-]", row[0])])

    def compile(self, source: Path, usings: Path, output: Path, kind: str) -> str:
        args = [self.dotnet, str(self.csc), "-nologo", "-noconfig", "-nostdlib", "-langversion:14",
                "-nullable:enable", "-unsafe", f"-t:{kind}", f"-out:{output}", *self.references,
                str(usings), str(source)]
        result = subprocess.run(args, capture_output=True, text=True)
        # CS5001 and other project-level errors are printed without a file prefix.
        return "\n".join(row for row in result.stdout.splitlines() if "error CS" in row)

    def write_runtime_config(self, dll: Path) -> None:
        dll.with_suffix(".runtimeconfig.json").write_text(
            '{"runtimeOptions":{"tfm":"net10.0","framework":'
            f'{{"name":"Microsoft.NETCore.App","version":"{self.runtime_version}"}}}}}}',
            encoding="utf-8")


def run_program(command: list[str], workdir: Path) -> tuple[int, str, str]:
    for csv in [*REPO.glob("Lab-6/*.csv"), *REPO.glob("Practise-2/*.csv")]:
        shutil.copy(csv, workdir)
    env = {**os.environ, "LANG": "en_US.UTF-8", "LC_ALL": "en_US.UTF-8", "DOTNET_CLI_TELEMETRY_OPTOUT": "1"}
    try:
        result = subprocess.run(command, cwd=workdir, stdin=subprocess.DEVNULL, capture_output=True,
                                timeout=TIMEOUT_SECONDS, env=env)
    except subprocess.TimeoutExpired:
        return -1, "", "timeout"
    return result.returncode, result.stdout.decode("utf-8", "replace"), result.stderr.decode("utf-8", "replace")


Result = tuple[str, str | None]  # (category, failure message or None)


def compare(block: Block, stdout: str, compare_all: bool) -> Result:
    if block.expected is None:
        return "ran, no output block", None
    if block.code.lstrip().startswith(ILLUSTRATED):
        return "ran, text block is an illustration", None
    if not compare_all:
        if APPROXIMATE_LABEL.search(block.label):
            return "ran, output marked approximate", None
        if any(marker in block.code for marker in NONDETERMINISTIC):
            return "ran, output nondeterministic", None
        if any("…" in row for row in block.expected):
            return "ran, output has … placeholders", None
    expected, got = normalize(block.expected), normalize(stdout)
    if expected == got:
        return "output compared", None
    for index in range(max(len(expected), len(got))):
        want = expected[index] if index < len(expected) else "<no line>"
        have = got[index] if index < len(got) else "<no line>"
        if want != have:
            return "failed", f"output differs at line {index + 1}:\n    expected: {want}\n    actual:   {have}"
    return "failed", "output differs"


def check_csharp(block: Block, dotnet: DotNet, scratch: Path, compare_all: bool) -> Result:
    if any(marker in block.head for marker in NOT_A_PROGRAM):
        return "skipped, marked as not a program", None
    if block.code.lstrip().startswith(FRAGMENTS):
        return "skipped, exercise fragment", None
    workdir = Path(tempfile.mkdtemp(dir=scratch))
    source = workdir / "Program.cs"
    source.write_text(block.code, encoding="utf-8")
    usings = workdir / "GlobalUsings.cs"
    usings.write_text(IMPLICIT_USINGS, encoding="utf-8")
    dll = workdir / "Program.dll"
    errors = dotnet.compile(source, usings, dll, "exe")
    if "CS5001" in errors:  # only type declarations: compile as a library
        errors = dotnet.compile(source, usings, dll, "library")
        return ("failed", errors) if errors else ("compiled, no entry point", None)
    if any(code in errors for code in EXCERPT_ERRORS):
        return "skipped, member excerpt", None
    if errors:
        return "failed", errors
    dotnet.write_runtime_config(dll)
    code, stdout, stderr = run_program([dotnet.dotnet, "exec", str(dll)], workdir)
    if "NotImplementedException" in stderr:
        return "ran, starter template", None
    if "Console.ReadLine" in block.code and code != 0:
        return "ran, needs console input", None
    if code != 0:
        return "failed", f"exit code {code}: {stderr.strip().splitlines()[0] if stderr.strip() else ''}"
    return compare(block, stdout, compare_all)


def check_cpp(block: Block, compiler: str, scratch: Path, compare_all: bool) -> Result:
    if not re.search(r"\bint\s+main\s*\(", block.code):
        return "skipped, C++ fragment without main()", None
    if "#include" not in block.code:
        return "skipped, main() continues the previous listing", None
    workdir = Path(tempfile.mkdtemp(dir=scratch))
    source = workdir / "main.cpp"
    source.write_text(block.code, encoding="utf-8")
    binary = workdir / "main"
    result = subprocess.run([compiler, "-std=c++20", "-O1", "-o", str(binary), str(source)],
                            capture_output=True, text=True)
    if result.returncode != 0:
        return "failed", "\n".join(row for row in result.stderr.splitlines() if "error" in row)
    code, stdout, stderr = run_program([str(binary)], workdir)
    if code != 0:
        return "failed", f"exit code {code}: {stderr.strip()}"
    return compare(block, stdout, compare_all)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("filter", nargs="?", default="", help="check only files whose path contains this text")
    parser.add_argument("--cpp", action="store_true", help="also build and run C++ blocks with main()")
    parser.add_argument("--jobs", type=int, default=os.cpu_count() or 4)
    parser.add_argument("--verbose", action="store_true", help="list every block whose output was not compared, with the reason")
    parser.add_argument("--compare-all", action="store_true",
                        help="also compare output marked approximate, nondeterministic or with … placeholders")
    options = parser.parse_args()

    files = sorted(p for p in REPO.rglob("*.md") if ".git" not in p.parts and options.filter in str(p.relative_to(REPO)))
    blocks = [b for f in files for b in extract(f) if b.lang == "csharp" or options.cpp]
    dotnet = DotNet()
    compiler = shutil.which("clang++") or shutil.which("g++")
    if options.cpp and compiler is None:
        sys.exit("--cpp needs clang++ or g++ on PATH")

    results: list[tuple[Block, str, str | None]] = []
    with tempfile.TemporaryDirectory() as scratch, concurrent.futures.ThreadPoolExecutor(options.jobs) as pool:
        def check(block: Block) -> Result:
            if block.lang == "csharp":
                return check_csharp(block, dotnet, Path(scratch), options.compare_all)
            return check_cpp(block, compiler, Path(scratch), options.compare_all)

        for block, (category, problem) in zip(blocks, pool.map(check, blocks)):
            results.append((block, category, problem))

    failures = [(block, problem) for block, category, problem in results if category == "failed"]
    for block, problem in failures:
        print(f"FAIL {block.where} ({block.lang})\n    {(problem or '').replace(chr(10), chr(10) + '    ')}")
    if options.verbose:
        for block, category, _ in results:
            if category not in ("failed", "output compared"):
                print(f"{category}: {block.where} ({block.lang})")
    print(f"Checked {len(blocks)} blocks: {len(failures)} failed")
    for lang in ("csharp", "cpp"):
        counts: dict[str, int] = {}
        for block, category, _ in results:
            if block.lang == lang:
                counts[category] = counts.get(category, 0) + 1
        if counts:
            print(f"  {lang}: " + ", ".join(f"{n} {c}" for c, n in sorted(counts.items(), key=lambda kv: -kv[1])))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
