import os

ROOT = r"D:\MIT\first semester\Exam note"

def w(s):
    with open(os.path.join(ROOT, "index.html"), "a", encoding="utf-8") as f:
        f.write(s + "\n")

# Clear file first
with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
    f.write("")

# ============================================================
w(r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>MIT Programming in Python - Complete Study Notes</title>
<style>
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
:root {
  --primary: #1e3a5f; --primary-light: #2d5a8e; --accent: #e8a838;
  --bg: #f4f6f9; --card: #fff; --text: #1a1a2e; --text-light: #555;
  --border: #dde1e7; --code-bg: #1e1e2e;
  --success: #27ae60; --info: #2980b9; --warning: #f39c12;
  --sidebar-w: 300px; --header-h: 60px;
}
body { font-family: 'Segoe UI', system-ui, -apple-system, sans-serif; background: var(--bg); color: var(--text); line-height: 1.7; }
a { color: var(--primary-light); text-decoration: none; }
a:hover { text-decoration: underline; }
.header { position: fixed; top: 0; left: 0; right: 0; height: var(--header-h); background: var(--primary); color: #fff; display: flex; align-items: center; padding: 0 20px; z-index: 100; box-shadow: 0 2px 8px rgba(0,0,0,0.15); }
.header h1 { font-size: 1.2rem; font-weight: 600; }
.header h1 span { color: var(--accent); }
.menu-toggle { display: none; background: none; border: none; color: #fff; font-size: 1.5rem; cursor: pointer; margin-right: 15px; }
.sidebar { position: fixed; top: var(--header-h); left: 0; bottom: 0; width: var(--sidebar-w); background: var(--card); border-right: 1px solid var(--border); overflow-y: auto; z-index: 50; transition: transform 0.3s; }
.sidebar::-webkit-scrollbar { width: 5px; }
.sidebar::-webkit-scrollbar-thumb { background: #ccc; border-radius: 3px; }
.sidebar .unit-group { border-bottom: 1px solid var(--border); }
.sidebar .unit-header { padding: 12px 18px; font-weight: 600; font-size: 0.9rem; color: var(--primary); cursor: pointer; display: flex; justify-content: space-between; align-items: center; background: #fafbfc; }
.sidebar .unit-header:hover { background: #eef1f5; }
.sidebar .unit-header .arrow { transition: transform 0.3s; font-size: 0.7rem; }
.sidebar .unit-header.active .arrow { transform: rotate(90deg); }
.sidebar .topic-list { list-style: none; }
.sidebar .topic-list li { border-top: 1px solid #f0f0f0; }
.sidebar .topic-list a { display: block; padding: 8px 18px 8px 28px; font-size: 0.82rem; color: var(--text-light); }
.sidebar .topic-list a:hover, .sidebar .topic-list a.active { color: var(--primary); background: #e8f0fe; text-decoration: none; }
.main { margin-left: var(--sidebar-w); margin-top: var(--header-h); padding: 30px 40px; max-width: 1000px; }
.card { background: var(--card); border-radius: 10px; box-shadow: 0 1px 4px rgba(0,0,0,0.06); margin-bottom: 30px; overflow: hidden; }
.card-header { padding: 18px 25px; background: var(--primary); color: #fff; font-weight: 600; font-size: 1.1rem; }
.card-body { padding: 25px; }
.section { margin-bottom: 40px; scroll-margin-top: calc(var(--header-h) + 20px); }
.section h2 { font-size: 1.5rem; color: var(--primary); margin-bottom: 15px; padding-bottom: 8px; border-bottom: 3px solid var(--accent); }
.section h3 { font-size: 1.15rem; color: var(--primary-light); margin: 20px 0 10px; }
.section h4 { font-size: 1rem; color: #333; margin: 15px 0 8px; }
.section p { margin-bottom: 12px; color: var(--text-light); }
.section ul, .section ol { margin: 8px 0 15px 25px; color: var(--text-light); }
.section li { margin-bottom: 5px; }
pre { background: var(--code-bg); color: #e4e4e4; border-radius: 8px; padding: 16px 20px; overflow-x: auto; margin: 12px 0; font-size: 0.85rem; line-height: 1.55; font-family: 'Cascadia Code', 'Fira Code', 'Consolas', monospace; }
code { font-family: 'Cascadia Code', 'Fira Code', 'Consolas', monospace; background: #eef1f5; padding: 2px 6px; border-radius: 4px; font-size: 0.85em; }
pre code { background: none; padding: 0; border-radius: 0; font-size: 0.85rem; }
.code-keyword { color: #c792ea; }
.code-builtin { color: #82aaff; }
.code-string { color: #c3e88d; }
.code-number { color: #f78c6c; }
.code-comment { color: #676e95; font-style: italic; }
.code-function { color: #82aaff; }
.diagram { display: flex; justify-content: center; margin: 20px 0; }
.diagram svg { max-width: 100%; border-radius: 8px; box-shadow: 0 1px 6px rgba(0,0,0,0.08); }
.diagram-caption { text-align: center; font-size: 0.85rem; color: var(--text-light); margin-top: 8px; font-style: italic; }
.key-points { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 12px; margin: 15px 0; }
.key-point { background: #f8f9fc; border-radius: 8px; padding: 12px 15px; border: 1px solid var(--border); font-size: 0.88rem; }
.key-point strong { color: var(--primary); display: block; margin-bottom: 4px; }
@media (max-width: 900px) {
  .sidebar { transform: translateX(-100%); }
  .sidebar.open { transform: translateX(0); }
  .main { margin-left: 0; padding: 20px; }
  .menu-toggle { display: block; }
}
@media (max-width: 600px) { .main { padding: 15px; } .key-points { grid-template-columns: 1fr; } }
table { width: 100%; border-collapse: collapse; margin: 12px 0; font-size: 0.88rem; }
th, td { padding: 8px 12px; text-align: left; border: 1px solid var(--border); }
th { background: var(--primary); color: #fff; font-weight: 600; }
tr:nth-child(even) { background: #f8f9fc; }
</style>
</head>
<body>

<header class="header">
  <button class="menu-toggle" onclick="document.querySelector('.sidebar').classList.toggle('open')">&#9776;</button>
  <h1><span>MIT</span> Programming in Python - Complete Study Notes</h1>
</header>

<nav class="sidebar" id="sidebar">
  <div class="unit-group">
    <div class="unit-header active" onclick="toggleUnit(this)">
      <span>Unit 1: Procedural Python</span><span class="arrow">&#9654;</span>
    </div>
    <ul class="topic-list">
      <li><a href="#u1-tokens" class="active" onclick="closeSidebar()">Tokens, Keywords, Identifiers</a></li>
      <li><a href="#u1-datatypes" onclick="closeSidebar()">Data Types, Variables &amp; Constants</a></li>
      <li><a href="#u1-operators" onclick="closeSidebar()">Operators &amp; Precedence</a></li>
      <li><a href="#u1-control" onclick="closeSidebar()">Control Flow</a></li>
      <li><a href="#u1-functions" onclick="closeSidebar()">Functions</a></li>
      <li><a href="#u1-strings" onclick="closeSidebar()">Strings</a></li>
      <li><a href="#u1-ds" onclick="closeSidebar()">Lists, Tuples, Sets, Dicts</a></li>
    </ul>
  </div>
  <div class="unit-group">
    <div class="unit-header" onclick="toggleUnit(this)">
      <span>Unit 2: OOP Python</span><span class="arrow">&#9654;</span>
    </div>
    <ul class="topic-list" style="display:none">
      <li><a href="#u2-class" onclick="closeSidebar()">Class, Object, Constructor</a></li>
      <li><a href="#u2-encaps" onclick="closeSidebar()">Encapsulation &amp; Static Methods</a></li>
      <li><a href="#u2-overload" onclick="closeSidebar()">Method &amp; Operator Overloading</a></li>
      <li><a href="#u2-inherit" onclick="closeSidebar()">Inheritance &amp; Polymorphism</a></li>
      <li><a href="#u2-abstract" onclick="closeSidebar()">Abstract Classes &amp; Enum</a></li>
      <li><a href="#u2-except" onclick="closeSidebar()">Exception Handling</a></li>
      <li><a href="#u2-files" onclick="closeSidebar()">File Handling</a></li>
      <li><a href="#u2-regex" onclick="closeSidebar()">Regular Expressions</a></li>
    </ul>
  </div>
  <div class="unit-group">
    <div class="unit-header" onclick="toggleUnit(this)">
      <span>Unit 3: Libraries</span><span class="arrow">&#9654;</span>
    </div>
    <ul class="topic-list" style="display:none">
      <li><a href="#u3-numpy" onclick="closeSidebar()">NumPy Basics</a></li>
      <li><a href="#u3-numpy-adv" onclick="closeSidebar()">NumPy Advanced</a></li>
      <li><a href="#u3-pandas" onclick="closeSidebar()">Pandas</a></li>
      <li><a href="#u3-matplotlib" onclick="closeSidebar()">Matplotlib</a></li>
    </ul>
  </div>
  <div class="unit-group">
    <div class="unit-header" onclick="toggleUnit(this)">
      <span>Unit 4: Data Processing</span><span class="arrow">&#9654;</span>
    </div>
    <ul class="topic-list" style="display:none">
      <li><a href="#u4-load" onclick="closeSidebar()">Data Loading &amp; File Formats</a></li>
      <li><a href="#u4-wrangle" onclick="closeSidebar()">Data Wrangling</a></li>
      <li><a href="#u4-agg" onclick="closeSidebar()">Data Aggregation &amp; GroupBy</a></li>
    </ul>
  </div>
  <div class="unit-group">
    <div class="unit-header" onclick="toggleUnit(this)">
      <span>Important Q&amp;A</span><span class="arrow">&#9654;</span>
    </div>
    <ul class="topic-list" style="display:none">
      <li><a href="#important-qa" onclick="closeSidebar()">All 24 Exam Questions</a></li>
    </ul>
  </div>
</nav>

<main class="main">
""")

# ============================================================
# UNIT 1
# ============================================================
w("""
<div class="section" id="u1-tokens">
  <h2>Unit 1: Procedural Python</h2>
  <div class="card">
    <div class="card-header">1.1 Tokens, Reserved Words, Identifiers</div>
    <div class="card-body">
      <h3>Tokens</h3>
      <p>Tokens are the smallest individual units in a Python program. The Python interpreter breaks code into tokens.</p>
      <div class="key-points">
        <div class="key-point"><strong>Keywords</strong> Reserved words (if, else, while, def, class)</div>
        <div class="key-point"><strong>Identifiers</strong> Names for variables, functions, classes</div>
        <div class="key-point"><strong>Literals</strong> Constants like 42, 3.14, "hello"</div>
        <div class="key-point"><strong>Operators</strong> +, -, *, /, =, ==</div>
        <div class="key-point"><strong>Delimiters</strong> (, ), [, ], {, }, :, ;</div>
      </div>

      <h3>Reserved Words (Keywords)</h3>
      <p>Python has 35+ reserved words that cannot be used as identifiers:</p>
      <pre><code>False  None  True  and  as  assert  async  await  break  class  continue  def  del  elif  else  except  finally  for  from  global  if  import  in  is  lambda  nonlocal  not  or  pass  raise  return  try  while  with  yield</code></pre>

      <h3>Identifiers - Naming Rules</h3>
      <ul>
        <li>Must start with a letter (a-z, A-Z) or underscore _</li>
        <li>Followed by letters, digits, or underscores</li>
        <li>Case-sensitive (myVar != myvar)</li>
        <li>Cannot be a reserved keyword</li>
        <li>Convention: snake_case for variables/functions, CamelCase for classes</li>
      </ul>

      <h3>Comments</h3>
      <pre><code># This is a single-line comment
x = 10  # Inline comment

\"\"\"Multi-line comment
   or docstring - explains what a function/class does\"\"\"</code></pre>

      <h3>Escape Sequences</h3>
      <div class="key-points">
        <div class="key-point"><strong>\\\\n</strong> Newline</div>
        <div class="key-point"><strong>\\\\t</strong> Tab</div>
        <div class="key-point"><strong>\\\\\\\\</strong> Backslash</div>
        <div class="key-point"><strong>\\\\'</strong> Single quote</div>
        <div class="key-point"><strong>\\\\\\"</strong> Double quote</div>
        <div class="key-point"><strong>\\\\r</strong> Carriage return</div>
      </div>
    </div>
  </div>
</div>
""")

w("""
<div class="section" id="u1-datatypes">
  <div class="card">
    <div class="card-header">1.2 Data Types, Variables, Constants &amp; Literals</div>
    <div class="card-body">
      <h3>Built-in Data Types</h3>
      <table>
        <tr><th>Category</th><th>Types</th><th>Example</th></tr>
        <tr><td>Numeric</td><td>int, float, complex</td><td>42, 3.14, 2+3j</td></tr>
        <tr><td>Text</td><td>str</td><td>"hello", 'world'</td></tr>
        <tr><td>Sequence</td><td>list, tuple, range</td><td>[1,2], (1,2), range(5)</td></tr>
        <tr><td>Mapping</td><td>dict</td><td>{"a": 1}</td></tr>
        <tr><td>Set</td><td>set, frozenset</td><td>{1,2}</td></tr>
        <tr><td>Boolean</td><td>bool</td><td>True, False</td></tr>
        <tr><td>Binary</td><td>bytes, bytearray, memoryview</td><td>b"hello"</td></tr>
      </table>

      <h3>Variables &amp; Constants</h3>
      <p>Python is dynamically typed - no need to declare type. Variables are created on assignment.</p>
      <pre><code>x = 10       # int
name = "MIT"  # str
pi = 3.14159  # float

# Constants (by convention, UPPERCASE)
MAX_SIZE = 100
TAX_RATE = 0.13</code></pre>

      <h3>Literals</h3>
      <p>A literal is a raw value written directly in code:</p>
      <pre><code>42          # Integer literal
3.14        # Float literal
"Hello"     # String literal
True        # Boolean literal
None        # None literal</code></pre>

      <div class="diagram">
        <svg width="650" height="220" viewBox="0 0 650 220">
          <rect x="10" y="10" width="630" height="200" rx="12" fill="#f8f9fc" stroke="#dde1e7"/>
          <text x="320" y="40" text-anchor="middle" font-weight="bold" fill="#1e3a5f" font-size="16">Python Data Types Hierarchy</text>
          <rect x="240" y="60" width="160" height="36" rx="18" fill="#1e3a5f"/>
          <text x="320" y="84" text-anchor="middle" fill="#fff" font-size="13" font-weight="600">Numeric</text>
          <rect x="60" y="120" width="130" height="32" rx="16" fill="#2d5a8e"/>
          <text x="125" y="141" text-anchor="middle" fill="#fff" font-size="12">int</text>
          <rect x="210" y="120" width="130" height="32" rx="16" fill="#2d5a8e"/>
          <text x="275" y="141" text-anchor="middle" fill="#fff" font-size="12">float</text>
          <rect x="360" y="120" width="130" height="32" rx="16" fill="#2d5a8e"/>
          <text x="425" y="141" text-anchor="middle" fill="#fff" font-size="12">complex</text>
          <rect x="100" y="170" width="130" height="32" rx="16" fill="#2980b9"/>
          <text x="165" y="191" text-anchor="middle" fill="#fff" font-size="12">Sequence</text>
          <rect x="260" y="170" width="120" height="32" rx="16" fill="#2980b9"/>
          <text x="320" y="191" text-anchor="middle" fill="#fff" font-size="12">Mapping</text>
          <rect x="410" y="170" width="110" height="32" rx="16" fill="#2980b9"/>
          <text x="465" y="191" text-anchor="middle" fill="#fff" font-size="12">Set</text>
          <line x1="320" y1="96" x2="125" y2="120" stroke="#aaa" stroke-width="1.5"/>
          <line x1="320" y1="96" x2="275" y2="120" stroke="#aaa" stroke-width="1.5"/>
          <line x1="320" y1="96" x2="425" y2="120" stroke="#aaa" stroke-width="1.5"/>
          <line x1="320" y1="96" x2="165" y2="170" stroke="#aaa" stroke-width="1.5" stroke-dasharray="4"/>
          <line x1="320" y1="96" x2="320" y2="170" stroke="#aaa" stroke-width="1.5" stroke-dasharray="4"/>
          <line x1="320" y1="96" x2="465" y2="170" stroke="#aaa" stroke-width="1.5" stroke-dasharray="4"/>
        </svg>
      </div>
    </div>
  </div>
</div>
""")

w("""
<div class="section" id="u1-operators">
  <div class="card">
    <div class="card-header">1.3 Operators &amp; Operator Precedence</div>
    <div class="card-body">
      <h3>Types of Operators</h3>
      <table>
        <tr><th>Category</th><th>Operators</th><th>Example</th></tr>
        <tr><td>Arithmetic</td><td>+ - * / // % **</td><td>5 // 2 = 2, 5 % 2 = 1</td></tr>
        <tr><td>Comparison</td><td>== != &lt; &gt; &lt;= &gt;=</td><td>5 &gt; 3 --> True</td></tr>
        <tr><td>Logical</td><td>and or not</td><td>True and False --> False</td></tr>
        <tr><td>Assignment</td><td>= += -= *= /= //= %= **=</td><td>x += 5</td></tr>
        <tr><td>Bitwise</td><td>&amp; | ^ ~ &lt;&lt; &gt;&gt;</td><td>5 &amp; 3 = 1</td></tr>
        <tr><td>Membership</td><td>in not in</td><td>"a" in "cat" --> True</td></tr>
        <tr><td>Identity</td><td>is is not</td><td>x is None</td></tr>
      </table>

      <h3>Operator Precedence (Highest to Lowest)</h3>
      <pre><code>1.  ()  - Parentheses
2.  **   - Exponentiation
3.  +x, -x, ~x - Unary operators
4.  *, /, //, % - Multiplication, division, floor div, modulus
5.  +, - - Addition, subtraction
6.  &lt;&lt;, &gt;&gt; - Bitwise shift
7.  &amp; - Bitwise AND
8.  ^ - Bitwise XOR
9.  | - Bitwise OR
10. ==, !=, &lt;, &gt;, &lt;=, &gt;= - Comparisons
11. not - Logical NOT
12. and - Logical AND
13. or - Logical OR
14. =, +=, -=, etc. - Assignment</code></pre>

      <h3>Numbers</h3>
      <pre><code>a = 0b1010   # Binary  -> 10
b = 0o12     # Octal   -> 10
c = 0xA      # Hex     -> 10
d = 1.5e4    # Scientific -> 15000.0
e = 2+3j     # Complex -> real=2, imag=3</code></pre>
    </div>
  </div>
</div>
""")

w("""
<div class="section" id="u1-control">
  <div class="card">
    <div class="card-header">1.4 Control Flow</div>
    <div class="card-body">
      <h3>Conditional Statements (if-elif-else)</h3>
      <pre><code>score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "D"

print(grade)  # B</code></pre>

      <h3>Ternary (Conditional) Operator</h3>
      <pre><code>age = 20
status = "Adult" if age >= 18 else "Minor"</code></pre>

      <h3>Loops - for</h3>
      <pre><code># Iterate over a range
for i in range(5):     # range(5) -> 0,1,2,3,4
    print(i, end=" ")
# Output: 0 1 2 3 4

# Iterate over a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit.upper())</code></pre>

      <h3>Loops - while</h3>
      <pre><code>count = 0
while count < 5:
    print(count, end=" ")
    count += 1
# Output: 0 1 2 3 4</code></pre>

      <div class="diagram">
        <svg width="550" height="300" viewBox="0 0 550 300">
          <rect x="10" y="10" width="530" height="280" rx="12" fill="#f8f9fc" stroke="#dde1e7"/>
          <text x="275" y="35" text-anchor="middle" font-weight="bold" fill="#1e3a5f" font-size="15">Control Flow in Python</text>
          <rect x="30" y="55" width="230" height="40" rx="8" fill="#2980b9"/>
          <text x="145" y="80" text-anchor="middle" fill="#fff" font-size="12" font-weight="600">if condition</text>
          <polygon points="260,75 275,65 275,85" fill="#aaa"/>
          <text x="298" y="72" font-size="11" fill="#555">True</text>
          <rect x="30" y="110" width="230" height="40" rx="8" fill="#27ae60"/>
          <text x="145" y="135" text-anchor="middle" fill="#fff" font-size="11">Execute block</text>
          <polygon points="260,130 275,120 275,140" fill="#aaa"/>
          <text x="298" y="127" font-size="11" fill="#555">False</text>
          <rect x="30" y="165" width="230" height="40" rx="8" fill="#e67e22"/>
          <text x="145" y="190" text-anchor="middle" fill="#fff" font-size="11">elif / else</text>
          <rect x="30" y="220" width="230" height="40" rx="8" fill="#27ae60"/>
          <text x="145" y="245" text-anchor="middle" fill="#fff" font-size="11">Alternative block</text>
          <rect x="320" y="55" width="200" height="40" rx="8" fill="#9b59b6"/>
          <text x="420" y="80" text-anchor="middle" fill="#fff" font-size="12" font-weight="600">for item in iterable</text>
          <rect x="340" y="115" width="160" height="40" rx="8" fill="#27ae60"/>
          <text x="420" y="140" text-anchor="middle" fill="#fff" font-size="11">Execute block</text>
          <path d="M420,155 L420,200 L340,200 L340,175" fill="none" stroke="#e74c3c" stroke-width="1.5" stroke-dasharray="5,3"/>
          <text x="345" y="195" font-size="10" fill="#e74c3c">Next item</text>
          <rect x="340" y="210" width="160" height="40" rx="8" fill="#95a5a6"/>
          <text x="420" y="235" text-anchor="middle" fill="#fff" font-size="11">Exit loop</text>
          <line x1="320" y1="75" x2="340" y2="115" stroke="#aaa"/>
          <line x1="500" y1="75" x2="500" y2="230" stroke="#aaa"/>
          <line x1="500" y1="230" x2="500" y2="75" stroke="#aaa" stroke-dasharray="4"/>
          <polygon points="500,230 493,215 507,215" fill="#aaa"/>
        </svg>
      </div>

      <h3>Jump Statements</h3>
      <pre><code># break - exit loop immediately
for i in range(10):
    if i == 5:
        break
    print(i, end=" ")
# Output: 0 1 2 3 4

# continue - skip to next iteration
for i in range(5):
    if i == 2:
        continue
    print(i, end=" ")
# Output: 0 1 3 4

# pass - do nothing (placeholder)
if True:
    pass  # TODO: implement later</code></pre>
    </div>
  </div>
</div>
""")

w("""
<div class="section" id="u1-functions">
  <div class="card">
    <div class="card-header">1.5 Functions</div>
    <div class="card-body">
      <h3>Defining &amp; Calling Functions</h3>
      <pre><code>def greet(name):
    \"\"\"Return a greeting string.\"\"\"
    return f"Hello, {name}!"

message = greet("MIT")
print(message)  # Hello, MIT!</code></pre>

      <h3>Passing Arguments</h3>
      <pre><code># 1. Positional Arguments
def add(a, b):
    return a + b
add(3, 5)  # 8

# 2. Keyword Arguments
add(a=3, b=5)

# 3. Default Arguments
def power(base, exp=2):
    return base ** exp
power(3)     # 9
power(3, 3)  # 27

# 4. Variable-length (*args, **kwargs)
def sum_all(*args):
    return sum(args)
sum_all(1, 2, 3, 4)  # 10

def print_info(**kwargs):
    for key, val in kwargs.items():
        print(f"{key}: {val}")
print_info(name="MIT", year=2026)</code></pre>

      <h3>Global vs Local Variables</h3>
      <pre><code>global_var = 10  # Global scope

def my_func():
    local_var = 20  # Local scope
    global global_var  # Access global variable
    global_var += 5
    return local_var + global_var

print(my_func())  # 35
print(global_var)  # 15</code></pre>

      <h3>Recursive Functions</h3>
      <p>A function that calls itself. Must have a base case to terminate.</p>
      <pre><code>def factorial(n):
    if n <= 1:         # Base case
        return 1
    return n * factorial(n - 1)  # Recursive call

print(factorial(5))  # 120</code></pre>

      <div class="diagram">
        <svg width="500" height="210" viewBox="0 0 500 210">
          <rect x="10" y="10" width="480" height="190" rx="12" fill="#f8f9fc" stroke="#dde1e7"/>
          <text x="250" y="35" text-anchor="middle" font-weight="bold" fill="#1e3a5f" font-size="14">Recursion: factorial(5)</text>
          <rect x="210" y="50" width="80" height="30" rx="6" fill="#2d5a8e"/>
          <text x="250" y="70" text-anchor="middle" fill="#fff" font-size="11">5! = 120</text>
          <polygon points="250,80 245,88 255,88" fill="#aaa"/>
          <rect x="210" y="88" width="80" height="28" rx="6" fill="#2980b9"/>
          <text x="250" y="106" text-anchor="middle" fill="#fff" font-size="11">5 x 4!</text>
          <polygon points="250,116 245,124 255,124" fill="#aaa"/>
          <rect x="210" y="124" width="80" height="28" rx="6" fill="#2980b9"/>
          <text x="250" y="142" text-anchor="middle" fill="#fff" font-size="11">4 x 3!</text>
          <polygon points="250,152 245,160 255,160" fill="#aaa"/>
          <rect x="210" y="160" width="80" height="28" rx="6" fill="#27ae60"/>
          <text x="250" y="178" text-anchor="middle" fill="#fff" font-size="11">1 (base case)</text>
          <line x1="290" y1="65" x2="380" y2="50" stroke="#e74c3c" stroke-width="1.5"/>
          <text x="325" y="46" font-size="10" fill="#e74c3c">call chain</text>
          <line x1="290" y1="102" x2="380" y2="175" stroke="#27ae60" stroke-width="1.5"/>
          <text x="340" y="195" font-size="10" fill="#27ae60">return chain</text>
        </svg>
      </div>

      <h3>Lambda Expressions</h3>
      <p>Anonymous, single-expression functions created with <code>lambda</code>:</p>
      <pre><code># Syntax: lambda args: expression
square = lambda x: x ** 2
print(square(5))  # 25

# Used with map(), filter(), sorted()
nums = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, nums))
evens = list(filter(lambda x: x % 2 == 0, nums))</code></pre>
    </div>
  </div>
</div>
""")

w("""
<div class="section" id="u1-strings">
  <div class="card">
    <div class="card-header">1.6 Strings</div>
    <div class="card-body">
      <h3>String Operations</h3>
      <pre><code>s = "Hello, MIT"

# Concatenation
s + "!"           # "Hello, MIT!"

# Repetition
"Ha" * 3          # "HaHaHa"

# Indexing (0-based)
s[0]              # 'H'
s[-1]             # 'T' (last char)

# Slicing [start:stop:step]
s[0:5]            # "Hello"
s[7:]             # "MIT"
s[::-1]           # "TIM ,olleH" (reverse)</code></pre>

      <div class="diagram">
        <svg width="500" height="100" viewBox="0 0 500 100">
          <rect x="10" y="10" width="480" height="80" rx="10" fill="#f8f9fc" stroke="#dde1e7"/>
          <text x="250" y="30" text-anchor="middle" font-weight="bold" fill="#1e3a5f" font-size="13">String Indexing: "Hello, MIT"</text>
          <text x="55" y="55" fill="#e74c3c" font-size="12">H</text>
          <text x="95" y="55" fill="#333" font-size="12">e</text>
          <text x="135" y="55" fill="#333" font-size="12">l</text>
          <text x="175" y="55" fill="#333" font-size="12">l</text>
          <text x="215" y="55" fill="#333" font-size="12">o</text>
          <text x="255" y="55" fill="#333" font-size="12">,</text>
          <text x="295" y="55" fill="#333" font-size="12"> </text>
          <text x="325" y="55" fill="#e74c3c" font-size="12">M</text>
          <text x="365" y="55" fill="#333" font-size="12">I</text>
          <text x="405" y="55" fill="#333" font-size="12">T</text>
          <text x="55" y="75" fill="#e74c3c" font-size="9">0</text>
          <text x="95" y="75" fill="#888" font-size="9">1</text>
          <text x="135" y="75" fill="#888" font-size="9">2</text>
          <text x="175" y="75" fill="#888" font-size="9">3</text>
          <text x="215" y="75" fill="#888" font-size="9">4</text>
          <text x="255" y="75" fill="#888" font-size="9">5</text>
          <text x="295" y="75" fill="#888" font-size="9">6</text>
          <text x="325" y="75" fill="#e74c3c" font-size="9">7</text>
          <text x="365" y="75" fill="#888" font-size="9">8</text>
          <text x="405" y="75" fill="#888" font-size="9">9</text>
        </svg>
      </div>

      <h3>String Methods</h3>
      <pre><code>s = "  Hello, MIT!  "
s.lower()          # "  hello, mit!  "
s.upper()          # "  HELLO, MIT!  "
s.strip()          # "Hello, MIT!"
s.replace("MIT", "World")  # "  Hello, World!  "
s.split(",")       # ["  Hello", " MIT!  "]
"-".join(["a","b","c"])  # "a-b-c"
s.count("l")       # 2</code></pre>

      <h3>String Formatters</h3>
      <pre><code>name = "MIT"
year = 2026

# 1. f-strings (Python 3.6+) - recommended
print(f"{name} was founded in {year}")

# 2. .format()
print("{} was founded in {}".format(name, year))

# 3. %-formatting (old style)
print("%s was founded in %d" % (name, year))

# Format specifiers
pi = 3.14159265
print(f"{pi:.2f}")        # "3.14"
print(f"{pi:10.2f}")      # "      3.14"
print(f"{name:>10}")      # "       MIT"
print(f"{name:^10}")      # "   MIT    "</code></pre>
    </div>
  </div>
</div>
""")

w("""
<div class="section" id="u1-ds">
  <div class="card">
    <div class="card-header">1.7 Lists, Tuples, Sets &amp; Dictionaries</div>
    <div class="card-body">
      <h3>Lists (Mutable, Ordered)</h3>
      <pre><code>nums = [3, 1, 4, 1, 5]
nums.append(9)        # [3,1,4,1,5,9]
nums.insert(0, 0)     # [0,3,1,4,1,5,9]
nums.remove(1)        # removes first 1
popped = nums.pop()   # 9
nums.sort()           # [0,1,3,4,5]
nums.reverse()        # [5,4,3,1,0]
len(nums)             # 5
max(nums)             # 5</code></pre>

      <h3>List Comprehensions</h3>
      <pre><code># [expression for item in iterable if condition]
squares = [x**2 for x in range(10)]
evens = [x for x in range(20) if x % 2 == 0]
matrix = [[i+j for j in range(4)] for i in range(3)]</code></pre>

      <h3>Tuples (Immutable, Ordered)</h3>
      <pre><code>t = (1, 2, 3)
t[0]             # 1
t.count(1)       # 1
t.index(3)       # 2
a, b, c = t      # Tuple unpacking</code></pre>

      <h3>Sets (Mutable, Unordered, Unique)</h3>
      <pre><code>s = {1, 2, 3, 2, 1}  # {1, 2, 3}
s.add(4)          # {1,2,3,4}
s.remove(3)       # {1,2,4}

# Set operations
a = {1, 2, 3}; b = {3, 4, 5}
a | b  # Union: {1,2,3,4,5}
a & b  # Intersection: {3}
a - b  # Difference: {1,2}
a ^ b  # Symmetric diff: {1,2,4,5}</code></pre>

      <div class="diagram">
        <svg width="500" height="150" viewBox="0 0 500 150">
          <rect x="10" y="10" width="480" height="130" rx="12" fill="#f8f9fc" stroke="#dde1e7"/>
          <text x="250" y="32" text-anchor="middle" font-weight="bold" fill="#1e3a5f" font-size="14">Data Structure Comparison</text>
          <rect x="20" y="48" width="105" height="36" rx="8" fill="#3498db"/>
          <text x="72" y="71" text-anchor="middle" fill="#fff" font-size="10">List [ ]</text>
          <rect x="140" y="48" width="105" height="36" rx="8" fill="#9b59b6"/>
          <text x="192" y="71" text-anchor="middle" fill="#fff" font-size="10">Tuple ( )</text>
          <rect x="260" y="48" width="105" height="36" rx="8" fill="#e67e22"/>
          <text x="312" y="71" text-anchor="middle" fill="#fff" font-size="10">Set { }</text>
          <rect x="380" y="48" width="105" height="36" rx="8" fill="#27ae60"/>
          <text x="432" y="71" text-anchor="middle" fill="#fff" font-size="10">Dict {k:v}</text>
          <text x="72" y="106" fill="#555" font-size="9">Mutable</text>
          <text x="72" y="120" fill="#555" font-size="9">Ordered</text>
          <text x="192" y="106" fill="#555" font-size="9">Immutable</text>
          <text x="192" y="120" fill="#555" font-size="9">Ordered</text>
          <text x="312" y="106" fill="#555" font-size="9">Mutable</text>
          <text x="312" y="120" fill="#555" font-size="9">Unordered</text>
          <text x="432" y="106" fill="#555" font-size="9">Mutable</text>
          <text x="432" y="120" fill="#555" font-size="9">Key-Value</text>
        </svg>
      </div>

      <h3>Dictionaries (Mutable, Key-Value Pairs)</h3>
      <pre><code>student = {
    "name": "Alice",
    "age": 20,
    "subjects": ["Python", "Math"]
}

student["grade"] = "A"       # Add new key-value
student["age"] = 21          # Update value
student.get("name")          # "Alice"
student.keys()               # dict_keys([...])
student.values()             # dict_values([...])
student.items()              # (key, value) pairs

# Dict comprehension
squares = {x: x**2 for x in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}</code></pre>
    </div>
  </div>
</div>
""")

# ============================================================
# UNIT 2
# ============================================================
w("""
<div class="section" id="u2-class">
  <h2>Unit 2: Object Oriented Python</h2>
  <div class="card">
    <div class="card-header">2.1 Class, Object &amp; Constructor</div>
    <div class="card-body">
      <p><strong>OOP</strong> organizes code using objects that contain data (attributes) and behavior (methods).</p>

      <h3>Class Definition &amp; Object Creation</h3>
      <pre><code>class Student:
    \"\"\"Represents a university student.\"\"\"

    # Class attribute (shared by all instances)
    university = "MIT"

    # Constructor - called when object is created
    def __init__(self, name, age):
        self.name = name    # Instance attributes
        self.age = age

    # Instance method
    def introduce(self):
        return f"Hi, I'm {self.name} from {Student.university}"

# Creating objects
s1 = Student("Alice", 20)
s2 = Student("Bob", 22)
print(s1.introduce())  # "Hi, I'm Alice from MIT"</code></pre>

      <div class="diagram">
        <svg width="550" height="250" viewBox="0 0 550 250">
          <rect x="10" y="10" width="530" height="230" rx="12" fill="#f8f9fc" stroke="#dde1e7"/>
          <text x="275" y="35" text-anchor="middle" font-weight="bold" fill="#1e3a5f" font-size="15">Class vs Objects</text>
          <rect x="30" y="55" width="220" height="170" rx="10" fill="#1e3a5f"/>
          <text x="140" y="80" text-anchor="middle" fill="#fff" font-size="14" font-weight="600">Class: Student</text>
          <line x1="50" y1="92" x2="230" y2="92" stroke="rgba(255,255,255,0.3)"/>
          <text x="45" y="112" fill="#e8a838" font-size="11">Attributes</text>
          <text x="45" y="130" fill="#ccc" font-size="10">  university = "MIT"</text>
          <text x="45" y="150" fill="#ccc" font-size="10">  name, age (instance)</text>
          <text x="45" y="175" fill="#e8a838" font-size="11">Methods</text>
          <text x="45" y="195" fill="#ccc" font-size="10">  __init__()</text>
          <text x="45" y="212" fill="#ccc" font-size="10">  introduce()</text>
          <line x1="250" y1="140" x2="290" y2="140" stroke="#aaa" stroke-width="2"/>
          <polygon points="290,135 300,140 290,145" fill="#aaa"/>
          <text x="270" y="132" font-size="9" fill="#888">instantiate</text>
          <rect x="310" y="55" width="100" height="80" rx="8" fill="#27ae60"/>
          <text x="360" y="78" text-anchor="middle" fill="#fff" font-size="11" font-weight="600">s1</text>
          <line x1="320" y1="88" x2="400" y2="88" stroke="rgba(255,255,255,0.3)"/>
          <text x="318" y="105" fill="#fff" font-size="9">name="Alice"</text>
          <text x="318" y="122" fill="#fff" font-size="9">age=20</text>
          <rect x="310" y="155" width="100" height="80" rx="8" fill="#2980b9"/>
          <text x="360" y="178" text-anchor="middle" fill="#fff" font-size="11" font-weight="600">s2</text>
          <line x1="320" y1="188" x2="400" y2="188" stroke="rgba(255,255,255,0.3)"/>
          <text x="318" y="205" fill="#fff" font-size="9">name="Bob"</text>
          <text x="318" y="222" fill="#fff" font-size="9">age=22</text>
          <text x="440" y="105" fill="#555" font-size="9">(instances)</text>
        </svg>
      </div>
    </div>
  </div>
</div>
""")

w("""
<div class="section" id="u2-encaps">
  <div class="card">
    <div class="card-header">2.2 Access Modifiers &amp; Static Methods</div>
    <div class="card-body">
      <h3>Access Modifiers (Encapsulation)</h3>
      <p>Python uses naming conventions (not strict enforcement):</p>
      <table>
        <tr><th>Convention</th><th>Syntax</th><th>Meaning</th></tr>
        <tr><td>Public</td><td>self.name</td><td>Accessible from anywhere</td></tr>
        <tr><td>Protected</td><td>self._name</td><td>Internal use (single underscore)</td></tr>
        <tr><td>Private</td><td>self.__name</td><td>Name mangling (double underscore)</td></tr>
      </table>
      <pre><code>class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner           # Public
        self._branch = "Main"        # Protected
        self.__balance = balance     # Private

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):           # Getter
        return self.__balance

acc = BankAccount("Alice", 1000)
# acc.__balance -> AttributeError (name mangling)</code></pre>

      <h3>Static Methods &amp; Class Methods</h3>
      <pre><code>class MathUtils:
    # Static method - doesn't need self or cls
    @staticmethod
    def add(a, b):
        return a + b

    # Class method - receives cls instead of self
    @classmethod
    def from_string(cls, s):
        parts = s.split(",")
        return cls(parts[0], int(parts[1]))

# Call without creating instance
print(MathUtils.add(3, 5))  # 8</code></pre>
    </div>
  </div>
</div>
""")

w("""
<div class="section" id="u2-overload">
  <div class="card">
    <div class="card-header">2.3 Method Overloading &amp; Operator Overloading</div>
    <div class="card-body">
      <h3>Method Overloading</h3>
      <p>Python does <strong>not</strong> support traditional method overloading. Use default arguments or *args:</p>
      <pre><code>class Calculator:
    def add(self, a, b, c=None):
        if c is None:
            return a + b
        return a + b + c

calc = Calculator()
print(calc.add(2, 3))     # 5
print(calc.add(2, 3, 4))  # 9</code></pre>

      <h3>Operator Overloading</h3>
      <p>Define how operators work with your objects using "magic methods" (dunder methods):</p>
      <pre><code>class Vector:
    def __init__(self, x, y):
        self.x = x; self.y = y

    # Overload + operator
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    # Overload * operator
    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)

    # Overload string representation
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

v1 = Vector(2, 3)
v2 = Vector(4, 5)
v3 = v1 + v2  # Vector(6, 8)
v4 = v1 * 3   # Vector(6, 9)</code></pre>

      <h4>Common Magic Methods</h4>
      <table>
        <tr><th>Method</th><th>Operator</th><th>Usage</th></tr>
        <tr><td>__add__(self, other)</td><td>+</td><td>a + b</td></tr>
        <tr><td>__sub__(self, other)</td><td>-</td><td>a - b</td></tr>
        <tr><td>__mul__(self, other)</td><td>*</td><td>a * b</td></tr>
        <tr><td>__eq__(self, other)</td><td>==</td><td>a == b</td></tr>
        <tr><td>__len__(self)</td><td>len()</td><td>len(a)</td></tr>
        <tr><td>__str__(self)</td><td>str()</td><td>str(a)</td></tr>
      </table>
    </div>
  </div>
</div>
""")

w("""
<div class="section" id="u2-inherit">
  <div class="card">
    <div class="card-header">2.4 Inheritance &amp; Method Overriding</div>
    <div class="card-body">
      <h3>Inheritance</h3>
      <p>A class can inherit attributes and methods from a parent class:</p>
      <pre><code>class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

class Dog(Animal):
    def speak(self):               # Method overriding
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"

d = Dog("Buddy")
c = Cat("Whiskers")
print(d.speak())  # Woof!

# Using super() to call parent method
class Puppy(Dog):
    def speak(self):
        return super().speak() + " Yip!"</code></pre>

      <h3>Multiple Inheritance</h3>
      <pre><code>class Flyer:
    def fly(self):
        return "Flying..."

class Swimmer:
    def swim(self):
        return "Swimming..."

class Duck(Animal, Flyer, Swimmer):
    def speak(self):
        return "Quack!"</code></pre>

      <div class="diagram">
        <svg width="500" height="200" viewBox="0 0 500 200">
          <rect x="10" y="10" width="480" height="180" rx="12" fill="#f8f9fc" stroke="#dde1e7"/>
          <text x="250" y="35" text-anchor="middle" font-weight="bold" fill="#1e3a5f" font-size="14">Inheritance Hierarchy</text>
          <rect x="165" y="50" width="170" height="36" rx="18" fill="#1e3a5f"/>
          <text x="250" y="73" text-anchor="middle" fill="#fff" font-size="12" font-weight="600">Animal (Parent)</text>
          <line x1="200" y1="86" x2="150" y2="115" stroke="#aaa" stroke-width="1.5"/>
          <line x1="300" y1="86" x2="350" y2="115" stroke="#aaa" stroke-width="1.5"/>
          <rect x="65" y="115" width="140" height="36" rx="18" fill="#2980b9"/>
          <text x="135" y="138" text-anchor="middle" fill="#fff" font-size="11">Dog</text>
          <rect x="180" y="115" width="140" height="36" rx="18" fill="#27ae60"/>
          <text x="250" y="138" text-anchor="middle" fill="#fff" font-size="11">Cat</text>
          <rect x="300" y="115" width="140" height="36" rx="18" fill="#e67e22"/>
          <text x="370" y="138" text-anchor="middle" fill="#fff" font-size="11">Puppy</text>
          <line x1="135" y1="151" x2="250" y2="151" stroke="#aaa" stroke-dasharray="4"/>
          <line x1="370" y1="151" x2="250" y2="151" stroke="#aaa" stroke-dasharray="4"/>
          <polygon points="250,151 243,145 257,145" fill="#aaa"/>
          <text x="250" y="172" text-anchor="middle" fill="#555" font-size="9">Polymorphism: each class has its own speak()</text>
        </svg>
      </div>
    </div>
  </div>
</div>
""")

w("""
<div class="section" id="u2-abstract">
  <div class="card">
    <div class="card-header">2.5 Abstract Classes &amp; Enumerations</div>
    <div class="card-body">
      <h3>Abstract Classes</h3>
      <p>Abstract classes cannot be instantiated. Use the <code>abc</code> module:</p>
      <pre><code>from abc import ABC, abstractmethod

class Shape(ABC):           # Abstract Base Class
    def __init__(self, color):
        self.color = color

    @abstractmethod
    def area(self):          # Must be implemented by subclass
        pass

class Circle(Shape):
    def __init__(self, color, radius):
        super().__init__(color)
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2

# s = Shape("red") - TypeError! Can't instantiate
c = Circle("blue", 5)
print(c.area())  # 78.53975</code></pre>

      <h3>Enumerations</h3>
      <p>Enums define a set of named constants:</p>
      <pre><code>from enum import Enum

class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3

class Weekday(Enum):
    MONDAY = 1
    TUESDAY = 2
    # ...
    SUNDAY = 7

# Usage
today = Weekday.MONDAY
print(today.name)     # "MONDAY"
print(today.value)    # 1

if today == Weekday.MONDAY:
    print("Start of week!")</code></pre>
    </div>
  </div>
</div>
""")

w("""
<div class="section" id="u2-except">
  <div class="card">
    <div class="card-header">2.6 Exception Handling</div>
    <div class="card-body">
      <p>Exceptions handle runtime errors gracefully using <code>try-except-else-finally</code>:</p>
      <pre><code>try:
    num = int(input("Enter a number: "))
    result = 10 / num
    print(f"Result: {result}")

except ValueError:
    print("That's not a valid number!")

except ZeroDivisionError:
    print("Cannot divide by zero!")

except Exception as e:
    print(f"An error occurred: {e}")

else:  # Runs if no exception occurred
    print("Division successful!")

finally:  # Always runs (cleanup)
    print("Execution complete.")</code></pre>

      <h3>Custom Exceptions</h3>
      <pre><code>class InsufficientFundsError(Exception):
    def __init__(self, balance, amount):
        super().__init__(f"Need ${amount}, have ${balance}")
        self.balance = balance
        self.amount = amount

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(balance, amount)
    return balance - amount

try:
    withdraw(100, 200)
except InsufficientFundsError as e:
    print(e)  # "Need $200, have $100"</code></pre>

      <h3>Common Built-in Exceptions</h3>
      <div class="key-points">
        <div class="key-point"><strong>ValueError</strong> Invalid value</div>
        <div class="key-point"><strong>TypeError</strong> Wrong type</div>
        <div class="key-point"><strong>IndexError</strong> List index out of range</div>
        <div class="key-point"><strong>KeyError</strong> Dict key not found</div>
        <div class="key-point"><strong>FileNotFoundError</strong> File missing</div>
        <div class="key-point"><strong>ZeroDivisionError</strong> Division by zero</div>
      </div>
    </div>
  </div>
</div>
""")

w("""
<div class="section" id="u2-files">
  <div class="card">
    <div class="card-header">2.7 File Handling</div>
    <div class="card-body">
      <p>Use <code>open()</code> with context manager (<code>with</code>) for safe file operations:</p>

      <h3>Reading Files</h3>
      <pre><code># Using context manager (auto-closes file)
with open("data.txt", "r") as f:
    content = f.read()           # Entire file as string
    lines = f.readlines()        # List of lines
    for line in f:               # Iterate line by line
        print(line.strip())</code></pre>

      <h3>Writing Files</h3>
      <pre><code># Write (overwrites) / Append
with open("output.txt", "w") as f:
    f.write("Hello, MIT!\\n")
    f.writelines(["Line 1\\n", "Line 2\\n"])

with open("output.txt", "a") as f:
    f.write("This line is appended.\\n")</code></pre>

      <h3>File Modes</h3>
      <table>
        <tr><th>Mode</th><th>Description</th></tr>
        <tr><td>"r"</td><td>Read (default)</td></tr>
        <tr><td>"w"</td><td>Write (overwrites)</td></tr>
        <tr><td>"a"</td><td>Append</td></tr>
        <tr><td>"r+"</td><td>Read + Write</td></tr>
        <tr><td>"b"</td><td>Binary mode (e.g. "rb")</td></tr>
        <tr><td>"x"</td><td>Exclusive creation</td></tr>
      </table>
    </div>
  </div>
</div>
""")

w("""
<div class="section" id="u2-regex">
  <div class="card">
    <div class="card-header">2.8 Regular Expressions</div>
    <div class="card-body">
      <p>The <code>re</code> module provides pattern matching in strings:</p>
      <pre><code>import re

text = "Contact: alice@mit.edu, bob@gmail.com"

# Search for a pattern
match = re.search(r"\\w+@\\w+\\.\\w+", text)
print(match.group())  # "alice@mit.edu"

# Find all matches
emails = re.findall(r"\\w+@\\w+\\.\\w+", text)
# ['alice@mit.edu', 'bob@gmail.com']

# Replace
masked = re.sub(r"\\w+@\\w+\\.\\w+", "[EMAIL]", text)

# Split
parts = re.split(r"[, ]+", text)</code></pre>

      <h3>Common Regex Patterns</h3>
      <table>
        <tr><th>Pattern</th><th>Matches</th></tr>
        <tr><td>.</td><td>Any character except newline</td></tr>
        <tr><td>\\\\d</td><td>Digit (0-9)</td></tr>
        <tr><td>\\\\w</td><td>Word character (a-z, A-Z, 0-9, _)</td></tr>
        <tr><td>\\\\s</td><td>Whitespace</td></tr>
        <tr><td>^</td><td>Start of string</td></tr>
        <tr><td>$</td><td>End of string</td></tr>
        <tr><td>*</td><td>Zero or more</td></tr>
        <tr><td>+</td><td>One or more</td></tr>
        <tr><td>?</td><td>Zero or one</td></tr>
        <tr><td>{n,m}</td><td>Between n and m repetitions</td></tr>
        <tr><td>[abc]</td><td>Any of a, b, or c</td></tr>
        <tr><td>(...)</td><td>Capture group</td></tr>
      </table>
    </div>
  </div>
</div>
""")

# ============================================================
# UNIT 3
# ============================================================
w("""
<div class="section" id="u3-numpy">
  <h2>Unit 3: Libraries</h2>
  <div class="card">
    <div class="card-header">3.1 NumPy - Basics</div>
    <div class="card-body">
      <p>NumPy (Numerical Python) provides fast array operations and linear algebra.</p>

      <h3>Creating Arrays</h3>
      <pre><code>import numpy as np

# From a list
a = np.array([1, 2, 3, 4, 5])

# Multi-dimensional
b = np.array([[1, 2], [3, 4], [5, 6]])

# Built-in arrays
zeros = np.zeros((3, 4))     # 3x4 array of zeros
ones = np.ones((2, 3))       # 2x3 array of ones
eye = np.eye(4)              # 4x4 identity matrix
r = np.arange(0, 10, 2)      # [0, 2, 4, 6, 8]
l = np.linspace(0, 1, 5)     # [0.0, 0.25, 0.5, 0.75, 1.0]
rand = np.random.rand(3, 3)  # 3x3 random values [0,1)</code></pre>

      <h3>Array Attributes</h3>
      <pre><code>arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr.shape)    # (2, 3)
print(arr.ndim)     # 2
print(arr.size)     # 6
print(arr.dtype)    # int64</code></pre>
    </div>
  </div>
</div>
""")

w("""
<div class="section" id="u3-numpy-adv">
  <div class="card">
    <div class="card-header">3.2 NumPy - Advanced</div>
    <div class="card-body">
      <h3>Vectorized Operations &amp; Broadcasting</h3>
      <pre><code>a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

# Element-wise operations (no loops needed!)
print(a + b)     # [5, 7, 9]
print(a * b)     # [4, 10, 18]
print(a ** 2)    # [1, 4, 9]
print(a > 2)     # [False, False, True]

# Broadcasting
print(a + 10)    # [11, 12, 13]
mat = np.array([[1, 2], [3, 4]])
vec = np.array([10, 20])
print(mat + vec) # [[11, 22], [13, 24]]</code></pre>

      <h3>Slicing &amp; Indexing</h3>
      <pre><code>arr = np.arange(12).reshape(3, 4)
# [[ 0,  1,  2,  3],
#  [ 4,  5,  6,  7],
#  [ 8,  9, 10, 11]]

print(arr[0])               # First row
print(arr[:, 0])            # First column
print(arr[0:2, 1:3])        # Submatrix
print(arr[arr > 5])         # Boolean indexing
arr[arr > 5] = -1           # Assign where condition is True</code></pre>

      <h3>Array Functions</h3>
      <pre><code>arr = np.array([[3, 1], [6, 4]])

np.sum(arr)                # 14
np.mean(arr)               # 3.5
np.std(arr)                # standard deviation
np.sum(arr, axis=0)        # Sum columns: [9, 5]
np.sum(arr, axis=1)        # Sum rows: [4, 10]
np.sort(arr)               # Sort each row: [[1,3],[4,6]]
np.unique(arr)             # Unique values</code></pre>

      <h3>Linear Algebra with Arrays</h3>
      <pre><code>A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

# Matrix multiplication
C = np.dot(A, B)        # or A @ B
# [[19, 22],
#  [43, 50]]

# Transpose
A.T

# Inverse
np.linalg.inv(A)

# Determinant
np.linalg.det(A)

# Eigenvalues & eigenvectors
eigvals, eigvecs = np.linalg.eig(A)

# Solve linear equations: Ax = b
b = np.array([1, 2])
x = np.linalg.solve(A, b)</code></pre>

      <h3>Random Number Generation</h3>
      <pre><code>from numpy.random import default_rng
rng = default_rng()

rng.random((3, 3))         # Uniform [0,1)
rng.normal(0, 1, 10)       # Normal distribution
rng.integers(0, 10, 5)     # Random integers
rng.choice(["A","B","C"], 3, replace=True)
rng.shuffle(arr)           # Shuffle in-place</code></pre>

      <h3>File I/O with Arrays</h3>
      <pre><code># Save & load to/from binary .npy file
np.save("array.npy", arr)
loaded = np.load("array.npy")

# Text file I/O
np.savetxt("data.csv", arr, delimiter=",")
arr_from_csv = np.loadtxt("data.csv", delimiter=",")</code></pre>
    </div>
  </div>
</div>
""")

w("""
<div class="section" id="u3-pandas">
  <div class="card">
    <div class="card-header">3.3 Pandas</div>
    <div class="card-body">
      <p>Pandas provides DataFrames - 2D labeled data structures for data analysis.</p>

      <h3>Data Structures</h3>
      <pre><code>import pandas as pd
import numpy as np

# Series - 1D labeled array
s = pd.Series([10, 20, 30], index=["a", "b", "c"])

# DataFrame - 2D table
df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [20, 22, 21],
    "Grade": ["A", "B", "A"]
})</code></pre>

      <div class="diagram">
        <svg width="520" height="170" viewBox="0 0 520 170">
          <rect x="10" y="10" width="500" height="150" rx="10" fill="#f8f9fc" stroke="#dde1e7"/>
          <text x="260" y="32" text-anchor="middle" font-weight="bold" fill="#1e3a5f" font-size="14">Pandas DataFrame Structure</text>
          <rect x="30" y="46" width="80" height="24" rx="4" fill="#1e3a5f"/>
          <text x="70" y="63" text-anchor="middle" fill="#fff" font-size="10">Index</text>
          <rect x="115" y="46" width="90" height="24" rx="4" fill="#1e3a5f"/>
          <text x="160" y="63" text-anchor="middle" fill="#fff" font-size="10">Name</text>
          <rect x="210" y="46" width="60" height="24" rx="4" fill="#1e3a5f"/>
          <text x="240" y="63" text-anchor="middle" fill="#fff" font-size="10">Age</text>
          <rect x="275" y="46" width="70" height="24" rx="4" fill="#1e3a5f"/>
          <text x="310" y="63" text-anchor="middle" fill="#fff" font-size="10">Grade</text>
          <rect x="30" y="75" width="80" height="20" rx="3" fill="#eef1f5"/>
          <text x="45" y="89" fill="#555" font-size="10">0</text>
          <rect x="115" y="75" width="90" height="20" rx="3" fill="#fff"/>
          <text x="130" y="89" fill="#333" font-size="10">Alice</text>
          <rect x="210" y="75" width="60" height="20" rx="3" fill="#fff"/>
          <text x="225" y="89" fill="#333" font-size="10">20</text>
          <rect x="275" y="75" width="70" height="20" rx="3" fill="#fff"/>
          <text x="290" y="89" fill="#333" font-size="10">A</text>
          <rect x="30" y="100" width="80" height="20" rx="3" fill="#eef1f5"/>
          <text x="45" y="114" fill="#555" font-size="10">1</text>
          <rect x="115" y="100" width="90" height="20" rx="3" fill="#fff"/>
          <text x="130" y="114" fill="#333" font-size="10">Bob</text>
          <rect x="210" y="100" width="60" height="20" rx="3" fill="#fff"/>
          <text x="225" y="114" fill="#333" font-size="10">22</text>
          <rect x="275" y="100" width="70" height="20" rx="3" fill="#fff"/>
          <text x="290" y="114" fill="#333" font-size="10">B</text>
          <rect x="30" y="125" width="80" height="20" rx="3" fill="#eef1f5"/>
          <text x="45" y="139" fill="#555" font-size="10">2</text>
          <rect x="115" y="125" width="90" height="20" rx="3" fill="#fff"/>
          <text x="130" y="139" fill="#333" font-size="10">Charlie</text>
          <rect x="210" y="125" width="60" height="20" rx="3" fill="#fff"/>
          <text x="225" y="139" fill="#333" font-size="10">21</text>
          <rect x="275" y="125" width="70" height="20" rx="3" fill="#fff"/>
          <text x="290" y="139" fill="#333" font-size="10">A</text>
        </svg>
      </div>

      <h3>Essential Functionalities</h3>
      <pre><code>df.head(2)              # First 2 rows
df.info()               # Column types, non-null count
df.describe()           # Statistical summary
df.columns              # Column names
df.shape                # (rows, columns)

# Selecting data
df["Name"]              # Single column
df[["Name","Age"]]      # Multiple columns
df.iloc[0]              # First row by integer index
df.loc[0]               # First row by label
df[df["Age"] > 21]      # Boolean filtering

# Add/remove columns
df["Pass"] = df["Grade"] == "A"
df.drop("Pass", axis=1)</code></pre>

      <h3>Descriptive Statistics</h3>
      <pre><code>df["Age"].mean()             # 21.0
df["Age"].median()           # 21.0
df["Age"].std()              # 1.0
df["Age"].min()              # 20
df["Age"].max()              # 22
df["Age"].value_counts()     # Frequency count</code></pre>

      <h3>Handling Missing Data</h3>
      <pre><code># Detect missing values
df.isnull()                  # Boolean mask
df.isnull().sum()            # Count per column

# Drop missing
df.dropna()                  # Drop rows with any NaN
df.dropna(axis=1)            # Drop columns with any NaN

# Fill missing
df.fillna(0)                 # Fill with 0
df["Age"].fillna(df["Age"].mean())  # Fill with mean
df.ffill()                   # Forward fill
df.bfill()                   # Backward fill</code></pre>

      <h3>Hierarchical Indexing (MultiIndex)</h3>
      <pre><code>arrays = [["A","A","B","B"],
           [2023, 2024, 2023, 2024]]
index = pd.MultiIndex.from_arrays(arrays,
            names=["Dept", "Year"])
df_multi = pd.DataFrame({
    "Revenue": [100, 120, 90, 110]}, index=index)

# Selection with MultiIndex
df_multi.loc["A"]                    # All rows for dept A
df_multi.loc[("A", 2024)]            # Specific row
df_multi.xs(2024, level="Year")      # Cross-section</code></pre>
    </div>
  </div>
</div>
""")

w("""
<div class="section" id="u3-matplotlib">
  <div class="card">
    <div class="card-header">3.4 Matplotlib</div>
    <div class="card-body">
      <p>Matplotlib is the standard plotting library for Python.</p>

      <h3>Basic Plotting</h3>
      <pre><code>import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

plt.figure(figsize=(8, 4))
plt.plot(x, y1, label="sin(x)", color="blue", linewidth=2)
plt.plot(x, y2, label="cos(x)", color="red", linestyle="--")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Sine and Cosine Waves")
plt.legend()
plt.grid(True)
plt.show()</code></pre>

      <h3>Subplots</h3>
      <pre><code>fig, axes = plt.subplots(2, 2, figsize=(10, 8))

# Top-left: line plot
axes[0, 0].plot(x, y1)
axes[0, 0].set_title("Line Plot")

# Top-right: scatter plot
axes[0, 1].scatter(x[::5], y1[::5], c="red")
axes[0, 1].set_title("Scatter Plot")

# Bottom-left: histogram
data = np.random.randn(1000)
axes[1, 0].hist(data, bins=30, color="skyblue",
                 edgecolor="black")
axes[1, 0].set_title("Histogram")

# Bottom-right: bar chart
categories = ["A", "B", "C", "D"]
values = [3, 7, 2, 5]
axes[1, 1].bar(categories, values)
axes[1, 1].set_title("Bar Chart")

plt.tight_layout()
plt.show()</code></pre>

      <h3>Plotting with Pandas</h3>
      <pre><code>df = pd.DataFrame({
    "Year": [2020, 2021, 2022, 2023],
    "Sales": [100, 150, 130, 200],
    "Profit": [20, 35, 28, 50]
})

# Line plot directly from DataFrame
df.plot(x="Year", y=["Sales", "Profit"],
        kind="line", marker="o")
plt.title("Sales & Profit Over Time")
plt.show()

# Bar plot
df.plot(x="Year", y="Sales", kind="bar")
plt.show()

# Histogram
df["Sales"].hist(bins=10)
plt.show()</code></pre>

      <div class="diagram">
        <svg width="500" height="200" viewBox="0 0 500 200">
          <rect x="10" y="10" width="480" height="180" rx="12" fill="#f8f9fc" stroke="#dde1e7"/>
          <text x="250" y="32" text-anchor="middle" font-weight="bold" fill="#1e3a5f" font-size="14">Common Plot Types</text>
          <polyline points="50,140 80,100 110,120 140,60 170,90 200,40" fill="none" stroke="#3498db" stroke-width="2.5"/>
          <text x="125" y="165" text-anchor="middle" fill="#555" font-size="10">Line Plot</text>
          <circle cx="290" cy="90" r="12" fill="none" stroke="#e74c3c" stroke-width="2"/>
          <circle cx="320" cy="60" r="12" fill="none" stroke="#e74c3c" stroke-width="2"/>
          <circle cx="350" cy="120" r="12" fill="none" stroke="#e74c3c" stroke-width="2"/>
          <circle cx="380" cy="70" r="12" fill="none" stroke="#e74c3c" stroke-width="2"/>
          <text x="335" y="165" text-anchor="middle" fill="#555" font-size="10">Scatter</text>
          <rect x="60" y="30" width="20" height="100" rx="2" fill="#2ecc71"/>
          <rect x="90" y="50" width="20" height="80" rx="2" fill="#f39c12"/>
          <rect x="120" y="70" width="20" height="60" rx="2" fill="#e74c3c"/>
          <text x="100" y="165" text-anchor="middle" fill="#555" font-size="10">Bar Chart</text>
          <rect x="280" y="30" width="80" height="20" rx="3" fill="#3498db" opacity="0.6"/>
          <rect x="280" y="55" width="50" height="20" rx="3" fill="#3498db" opacity="0.6"/>
          <rect x="280" y="80" width="90" height="20" rx="3" fill="#3498db" opacity="0.6"/>
          <text x="320" y="125" text-anchor="middle" fill="#555" font-size="10">Histogram</text>
        </svg>
      </div>
    </div>
  </div>
</div>
""")

# ============================================================
# UNIT 4
# ============================================================
w("""
<div class="section" id="u4-load">
  <h2>Unit 4: Data Processing</h2>
  <div class="card">
    <div class="card-header">4.1 Data Loading, Storage &amp; File Formats</div>
    <div class="card-body">
      <h3>Reading &amp; Writing Text Formats</h3>
      <p>Pandas provides powerful I/O functions for various formats:</p>
      <pre><code>import pandas as pd

# CSV
df = pd.read_csv("data.csv")
df.to_csv("output.csv", index=False)

# Excel (requires openpyxl)
df = pd.read_excel("data.xlsx", sheet_name="Sheet1")
df.to_excel("output.xlsx", sheet_name="Results")

# JSON
df = pd.read_json("data.json")
df.to_json("output.json", orient="records")

# HTML tables
tables = pd.read_html("page.html")
df = tables[0]  # First HTML table

# SQL Databases
from sqlalchemy import create_engine
engine = create_engine("sqlite:///database.db")
df = pd.read_sql("SELECT * FROM students", engine)
df.to_sql("students", engine, if_exists="replace")</code></pre>

      <h3>Binary Data Formats</h3>
      <pre><code># Pickle - Python's native binary format
df.to_pickle("data.pkl")
df = pd.read_pickle("data.pkl")

# HDF5 (fast, large datasets)
df.to_hdf("data.h5", key="df", mode="w")
df = pd.read_hdf("data.h5", "df")

# Parquet (columnar storage, efficient)
df.to_parquet("data.parquet")
df = pd.read_parquet("data.parquet")</code></pre>

      <h3>Interacting with Web APIs</h3>
      <pre><code>import requests

# Fetch data from API
response = requests.get("https://api.example.com/data")
data = response.json()
df = pd.DataFrame(data)

# With authentication
headers = {"Authorization": "Bearer TOKEN"}
response = requests.get("https://api.example.com/data",
                        headers=headers)</code></pre>
    </div>
  </div>
</div>
""")

w("""
<div class="section" id="u4-wrangle">
  <div class="card">
    <div class="card-header">4.2 Data Wrangling</div>
    <div class="card-body">
      <h3>Combining &amp; Merging Datasets</h3>
      <pre><code>import pandas as pd

df1 = pd.DataFrame({"ID": [1, 2, 3],
                     "Name": ["Alice", "Bob", "Charlie"]})
df2 = pd.DataFrame({"ID": [1, 2, 4],
                     "Score": [85, 92, 78]})

# Merging (SQL-style joins)
inner = pd.merge(df1, df2, on="ID", how="inner")
left = pd.merge(df1, df2, on="ID", how="left")
right = pd.merge(df1, df2, on="ID", how="right")
outer = pd.merge(df1, df2, on="ID", how="outer")

# Concatenation (row-wise / column-wise)
# Row-wise (stacking)
combined = pd.concat([df1, df2], axis=0)

# Column-wise (side-by-side)
combined_col = pd.concat([df1, df2], axis=1)</code></pre>

      <div class="diagram">
        <svg width="550" height="220" viewBox="0 0 550 220">
          <rect x="10" y="10" width="530" height="200" rx="12" fill="#f8f9fc" stroke="#dde1e7"/>
          <text x="275" y="32" text-anchor="middle" font-weight="bold" fill="#1e3a5f" font-size="14">Merge Types (SQL Joins)</text>
          <rect x="30" y="48" width="120" height="70" rx="6" fill="#3498db" opacity="0.4"/>
          <text x="90" y="80" text-anchor="middle" fill="#1e3a5f" font-size="11">df1</text>
          <rect x="80" y="60" width="120" height="70" rx="6" fill="#e74c3c" opacity="0.4"/>
          <text x="140" y="95" text-anchor="middle" fill="#1e3a5f" font-size="11">df2</text>
          <text x="90" y="150" text-anchor="middle" fill="#555" font-size="10">inner: intersection</text>
          <rect x="200" y="48" width="120" height="70" rx="6" fill="#3498db" opacity="0.4"/>
          <text x="260" y="80" text-anchor="middle" fill="#1e3a5f" font-size="11">df1</text>
          <rect x="250" y="60" width="120" height="70" rx="6" fill="#e74c3c" opacity="0.3"/>
          <text x="260" y="100" text-anchor="middle" fill="#1e3a5f" font-size="11">df2</text>
          <text x="260" y="150" text-anchor="middle" fill="#555" font-size="10">left: df1 + matches</text>
          <rect x="380" y="48" width="120" height="70" rx="6" fill="#3498db" opacity="0.3"/>
          <text x="440" y="80" text-anchor="middle" fill="#1e3a5f" font-size="11">df1</text>
          <rect x="430" y="60" width="120" height="70" rx="6" fill="#e74c3c" opacity="0.4"/>
          <text x="490" y="95" text-anchor="middle" fill="#1e3a5f" font-size="11">df2</text>
          <text x="440" y="150" text-anchor="middle" fill="#555" font-size="10">outer: union</text>
        </svg>
      </div>

      <h3>Reshaping &amp; Pivoting</h3>
      <pre><code># pivot - reshape long to wide
pivoted = df.pivot(index="Date", columns="Product",
                   values="Sales")

# pivot_table - with aggregation
pivot_tbl = pd.pivot_table(df, values="Sales",
                           index="Region",
                           columns="Product",
                           aggfunc=np.mean)

# melt - wide to long (unpivot)
melted = pd.melt(df, id_vars=["ID"],
                 value_vars=["Math", "Science"],
                 var_name="Subject",
                 value_name="Score")</code></pre>

      <h3>Data Transformation</h3>
      <pre><code># Apply functions
df["Age_sq"] = df["Age"].apply(lambda x: x**2)
df["Category"] = df["Score"].apply(
    lambda x: "High" if x > 80 else "Low")

# Map values
df["Grade"] = df["Score"].map({
    90: "A", 80: "B", 70: "C"})

# Replace values
df.replace("old_value", "new_value")

# Rename columns
df.rename(columns={"Name": "Full Name"}, inplace=True)

# Sort values
df.sort_values("Age", ascending=False)

# Rank
df["Rank"] = df["Score"].rank()

# Binning / Discretization
bins = [0, 60, 80, 100]
labels = ["Fail", "Pass", "Excellent"]
df["Grade"] = pd.cut(df["Score"], bins=bins,
                     labels=labels)

# Remove duplicates
df.drop_duplicates(subset=["Name"])</code></pre>
    </div>
  </div>
</div>
""")

# ============================================================
# CLOSING
# ============================================================
w("""
<div class="section" id="u4-agg">
  <div class="card">
    <div class="card-header">4.3 Data Aggregation &amp; GroupBy</div>
    <div class="card-body">
      <h3>GroupBy Mechanics</h3>
      <p>The split-apply-combine pattern:</p>
      <pre><code>import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Dept": ["CS", "CS", "EE", "EE", "ME"],
    "Student": ["Alice", "Bob", "Charlie", "Diana", "Eve"],
    "Score": [85, 92, 78, 88, 95],
    "Hours": [20, 25, 18, 22, 30]
})

# Split into groups by Dept
grouped = df.groupby("Dept")

# Apply aggregation
print(grouped["Score"].mean())
print(grouped["Score"].agg(["mean", "std", "min", "max"]))
print(grouped.agg({"Score": "mean", "Hours": "sum"}))</code></pre>

      <div class="diagram">
        <svg width="500" height="140" viewBox="0 0 500 140">
          <rect x="10" y="10" width="480" height="120" rx="12" fill="#f8f9fc" stroke="#dde1e7"/>
          <text x="250" y="32" text-anchor="middle" font-weight="bold" fill="#1e3a5f" font-size="14">Split-Apply-Combine Pattern</text>
          <rect x="20" y="48" width="120" height="30" rx="6" fill="#3498db"/>
          <text x="80" y="68" text-anchor="middle" fill="#fff" font-size="11">Split</text>
          <polygon points="140,63 155,55 155,71" fill="#aaa"/>
          <rect x="160" y="48" width="120" height="30" rx="6" fill="#27ae60"/>
          <text x="220" y="68" text-anchor="middle" fill="#fff" font-size="11">Apply</text>
          <polygon points="280,63 295,55 295,71" fill="#aaa"/>
          <rect x="300" y="48" width="120" height="30" rx="6" fill="#e67e22"/>
          <text x="360" y="68" text-anchor="middle" fill="#fff" font-size="11">Combine</text>
          <text x="80" y="105" text-anchor="middle" fill="#555" font-size="9">Group by Dept</text>
          <text x="220" y="105" text-anchor="middle" fill="#555" font-size="9">Mean, Sum, etc.</text>
          <text x="360" y="105" text-anchor="middle" fill="#555" font-size="9">Result table</text>
        </svg>
      </div>

      <h3>Example: GroupBy Operations</h3>
      <pre><code># Group by multiple columns
grouped = df.groupby(["Dept", "Score"]).size()

# Iterate over groups
for name, group in df.groupby("Dept"):
    print(f"Dept: {name}")
    print(group)

# Transform (same shape as original)
df["Dept_Avg"] = df.groupby("Dept")["Score"].transform("mean")

# Filter groups
# Keep departments with avg score > 85
filtered = df.groupby("Dept").filter(
    lambda x: x["Score"].mean() > 85)

# Apply custom function
def top_student(group):
    return group.nlargest(1, "Score")

top = df.groupby("Dept").apply(top_student)</code></pre>

      <h3>Pivot Tables &amp; Cross-Tabulation</h3>
      <pre><code># Pivot Table - like Excel pivot tables
pivot = pd.pivot_table(df,
                       values="Score",
                       index="Dept",
                       columns="Student",
                       aggfunc=np.mean,
                       fill_value=0)

# Cross-Tabulation - frequency tables
ct = pd.crosstab(index=df["Dept"],
                 columns=df["Score"],
                 margins=True)

# Cross-tab with normalization
ct_pct = pd.crosstab(index=df["Dept"],
                     columns=df["Score"],
                     normalize="index")</code></pre>

      <h3>Practical Data Pipeline Example</h3>
      <pre><code># Complete data processing pipeline
import pandas as pd
import numpy as np

# 1. Load
df = pd.read_csv("sales_data.csv")

# 2. Clean
df.drop_duplicates(inplace=True)
df.fillna({"Revenue": df["Revenue"].median()}, inplace=True)

# 3. Transform
df["Year"] = pd.to_datetime(df["Date"]).dt.year
df["Profit"] = df["Revenue"] - df["Cost"]

# 4. Aggregate
summary = df.groupby(["Region", "Year"]).agg({
    "Revenue": ["sum", "mean"],
    "Profit": "sum",
    "Orders": "count"
}).round(2)

# 5. Export
summary.to_excel("sales_summary.xlsx")

print("Pipeline complete!")
print(summary.head())</code></pre>
    </div>
  </div>
</div>
""")

# ============================================================
# IMPORTANT QUESTIONS & ANSWERS
# ============================================================
w("""
<style>
.qa-block { margin-bottom: 30px; }
.qa-question { background: #e8f0fe; border-left: 4px solid var(--primary); padding: 12px 18px; font-weight: 600; color: var(--primary); border-radius: 0 8px 8px 0; margin-bottom: 10px; font-size: 1.02rem; }
.qa-answer { padding: 0 18px 15px; color: var(--text-light); }
.qa-answer pre { margin: 8px 0; }
.qa-answer table { margin: 8px 0; }
.exam-tip { background: #fff8e1; border-left: 4px solid var(--warning); padding: 10px 15px; border-radius: 0 6px 6px 0; margin: 10px 0; font-size: 0.88rem; }
.exam-tip strong { color: #e67e22; }
</style>

<div class="section" id="important-qa">
  <h2>Important Questions &amp; Answers (TU MIT Exam Focus)</h2>
  <p>Below are the most frequently asked exam questions with step-by-step answers and easy examples.</p>

  <!-- ============ UNIT 1 ============ -->
  <h3 style="margin-top:30px;">Unit 1: Procedural Python</h3>

  <div class="qa-block">
    <div class="qa-question">Q1: What are tokens in Python? Explain different types with examples.</div>
    <div class="qa-answer">
      <p><strong>Tokens</strong> are the smallest individual units in a Python program. The interpreter breaks code into tokens for parsing.</p>
      <table>
        <tr><th>Token Type</th><th>Example</th><th>Explanation</th></tr>
        <tr><td>Keywords</td><td><code>if, else, while, def, class</code></td><td>Reserved words with special meaning</td></tr>
        <tr><td>Identifiers</td><td><code>myVar, calculate_sum</code></td><td>Names given to variables/functions</td></tr>
        <tr><td>Literals</td><td><code>42, 3.14, "hello"</code></td><td>Fixed values written in code</td></tr>
        <tr><td>Operators</td><td><code>+, -, *, /, =</code></td><td>Symbols that perform operations</td></tr>
        <tr><td>Delimiters</td><td><code>( ), [ ], { }, :</code></td><td>Punctuation that structures code</td></tr>
      </table>
      <pre><code># Example showing all token types
if x == 10:    # if, x, ==, 10, :  are all tokens
    print(x)   # print, (, x, )  are tokens</code></pre>
      <div class="exam-tip"><strong>Exam Tip:</strong> Be ready to identify tokens from a given code snippet. Common question: "List all tokens in: <code>for i in range(5): print(i)</code>"</div>
    </div>
  </div>

  <div class="qa-block">
    <div class="qa-question">Q2: Explain Python's data types with examples. Differentiate between mutable and immutable types.</div>
    <div class="qa-answer">
      <p><strong>Mutable</strong> types can be changed after creation; <strong>Immutable</strong> types cannot.</p>
      <table>
        <tr><th>Category</th><th>Type</th><th>Mutable?</th><th>Example</th></tr>
        <tr><td>Numeric</td><td>int, float, complex</td><td>No</td><td><code>x = 10; y = 3.14</code></td></tr>
        <tr><td>Text</td><td>str</td><td>No</td><td><code>s = "hello"</code></td></tr>
        <tr><td>Sequence</td><td>list</td><td><strong>Yes</strong></td><td><code>lst = [1, 2, 3]</code></td></tr>
        <tr><td>Sequence</td><td>tuple</td><td>No</td><td><code>t = (1, 2, 3)</code></td></tr>
        <tr><td>Mapping</td><td>dict</td><td><strong>Yes</strong></td><td><code>d = {"a": 1}</code></td></tr>
        <tr><td>Set</td><td>set</td><td><strong>Yes</strong></td><td><code>s = {1, 2, 3}</code></td></tr>
      </table>
      <pre><code># Mutable vs Immutable example
lst = [1, 2, 3]
lst[0] = 99      # OK - list is mutable
print(lst)       # [99, 2, 3]

tup = (1, 2, 3)
# tup[0] = 99   # TypeError! tuple is immutable

s = "hello"
# s[0] = "H"    # TypeError! string is immutable
s = "Hello"      # This creates a NEW string (reassignment)</code></pre>
      <div class="exam-tip"><strong>Exam Tip:</strong> This is a VERY common question. Remember: lists, dicts, sets are mutable; ints, floats, strings, tuples are immutable.</div>
    </div>
  </div>

  <div class="qa-block">
    <div class="qa-question">Q3: Write a Python program to check if a number is prime.</div>
    <div class="qa-answer">
      <pre><code>def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

# Test
num = int(input("Enter a number: "))
if is_prime(num):
    print(f"{num} is prime")
else:
    print(f"{num} is not prime")

# Output: Enter a number: 17
# 17 is prime</code></pre>
      <p><strong>How it works:</strong> Check divisibility from 2 up to sqrt(n). If any divides evenly, it's not prime.</p>
    </div>
  </div>

  <div class="qa-block">
    <div class="qa-question">Q4: Write a Python program to find the factorial of a number using recursion and iteration.</div>
    <div class="qa-answer">
      <pre><code># Method 1: Recursive
def factorial_rec(n):
    if n <= 1:        # Base case
        return 1
    return n * factorial_rec(n - 1)  # Recursive call

# Method 2: Iterative
def factorial_iter(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

n = 5
print(f"Recursive: {n}! = {factorial_rec(n)}")   # 120
print(f"Iterative: {n}! = {factorial_iter(n)}")   # 120

# Trace for factorial_rec(5):
# 5 * factorial_rec(4)
# 5 * 4 * factorial_rec(3)
# 5 * 4 * 3 * factorial_rec(2)
# 5 * 4 * 3 * 2 * factorial_rec(1)
# 5 * 4 * 3 * 2 * 1 = 120</code></pre>
      <div class="exam-tip"><strong>Exam Tip:</strong> Recursion questions are exam favorites. Must include: base case (stops recursion) and recursive case (calls itself).</div>
    </div>
  </div>

  <div class="qa-block">
    <div class="qa-question">Q5: Compare and contrast lists, tuples, sets, and dictionaries with examples.</div>
    <div class="qa-answer">
      <table>
        <tr><th>Feature</th><th>List</th><th>Tuple</th><th>Set</th><th>Dict</th></tr>
        <tr><td>Syntax</td><td><code>[1, 2, 3]</code></td><td><code>(1, 2, 3)</code></td><td><code>{1, 2, 3}</code></td><td><code>{"a": 1}</code></td></tr>
        <tr><td>Mutable?</td><td>Yes</td><td>No</td><td>Yes</td><td>Yes</td></tr>
        <tr><td>Ordered?</td><td>Yes</td><td>Yes</td><td>No</td><td>Yes (3.7+)</td></tr>
        <tr><td>Duplicates?</td><td>Allowed</td><td>Allowed</td><td>Not allowed</td><td>Keys: no; Values: yes</td></tr>
        <tr><td>Access</td><td>By index</td><td>By index</td><td>No indexing</td><td>By key</td></tr>
        <tr><td>Use case</td><td>General sequence</td><td>Fixed data</td><td>Unique items</td><td>Key-value pairs</td></tr>
      </table>
      <pre><code># Practical comparison
lst = [1, 2, 2, 3]       # [1, 2, 2, 3]
tup = (1, 2, 2, 3)       # (1, 2, 2, 3)
st = {1, 2, 2, 3}        # {1, 2, 3}  (duplicates removed!)
dct = {"a": 1, "b": 2}   # {"a": 1, "b": 2}

# When to use what?
# List:  shopping_cart = ["apple", "banana", "milk"]
# Tuple: days = ("Mon", "Tue", "Wed")  # fixed data
# Set:   unique_tags = {"python", "java", "python"}  # {"python", "java"}
# Dict:  student = {"name": "Alice", "age": 20}</code></pre>
    </div>
  </div>

  <div class="qa-block">
    <div class="qa-question">Q6: What are functions? Explain positional, keyword, default, and variable-length arguments with examples.</div>
    <div class="qa-answer">
      <pre><code># 1. Positional Arguments (order matters)
def add(a, b):
    return a + b
print(add(3, 5))  # 8

# 2. Keyword Arguments (name=value)
print(add(a=3, b=5))  # 8

# 3. Default Arguments (has default value)
def power(base, exp=2):
    return base ** exp
print(power(3))     # 9  (exp defaults to 2)
print(power(3, 3))  # 27

# 4. Variable-length: *args (tuple of arguments)
def sum_all(*args):
    return sum(args)
print(sum_all(1, 2, 3, 4, 5))  # 15

# 5. Variable-length: **kwargs (dict of keyword args)
def print_info(**kwargs):
    for key, val in kwargs.items():
        print(f"{key}: {val}")
print_info(name="Alice", age=20, grade="A")
# Output:
# name: Alice
# age: 20
# grade: A</code></pre>
      <div class="exam-tip"><strong>Exam Tip:</strong> Remember the order: <code>def func(pos, default=val, *args, **kwargs)</code></div>
    </div>
  </div>

  <div class="qa-block">
    <div class="qa-question">Q7: Explain list comprehension with examples. How is it better than traditional loops?</div>
    <div class="qa-answer">
      <p><strong>List comprehension</strong> provides a concise way to create lists. Syntax: <code>[expression for item in iterable if condition]</code></p>
      <pre><code># Traditional loop
squares = []
for x in range(10):
    squares.append(x ** 2)
# squares = [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# List comprehension (same result, 1 line)
squares = [x ** 2 for x in range(10)]

# With condition
evens = [x for x in range(20) if x % 2 == 0]
# [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

# Nested comprehension (matrix)
matrix = [[i * j for j in range(1, 4)] for i in range(1, 4)]
# [[1, 2, 3], [2, 4, 6], [3, 6, 9]]

# Dict comprehension
square_dict = {x: x ** 2 for x in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}</code></pre>
      <p><strong>Advantages:</strong> More concise, faster execution, more readable (for simple operations).</p>
    </div>
  </div>

  <div class="qa-block">
    <div class="qa-question">Q8: Explain string slicing and formatting in Python with examples.</div>
    <div class="qa-answer">
      <pre><code>s = "Programming in Python"

# Slicing: [start:stop:step]
print(s[0:11])        # "Programming"
print(s[:11])         # "Programming" (start defaults to 0)
print(s[12:])         # "in Python"
print(s[::-1])        # "nohtyP ni gnimmargorP" (reverse)
print(s[::2])         # "Pormigi yhn" (every 2nd char)

# String formatting - 3 methods
name = "MIT"
year = 2026

# f-string (Python 3.6+) - MODERN &amp; RECOMMENDED
print(f"{name} founded in {year}")

# .format()
print("{} founded in {}".format(name, year))

# %-formatting (old style)
print("%s founded in %d" % (name, year))

# Format specifiers
pi = 3.14159265
print(f"{pi:.2f}")        # "3.14"
print(f"{pi:10.2f}")      # "      3.14" (right-aligned, width 10)
print(f"{name:>10}")      # "       MIT"
print(f"{name:^10}")      # "   MIT    "
print(f"{name:<10}")      # "MIT       "</code></pre>
    </div>
  </div>

  <!-- ============ UNIT 2 ============ -->
  <h3 style="margin-top:40px;">Unit 2: Object Oriented Python</h3>

  <div class="qa-block">
    <div class="qa-question">Q9: What is a class? Explain constructor (__init__) with example.</div>
    <div class="qa-answer">
      <p>A <strong>class</strong> is a blueprint for creating objects. The <strong>constructor (__init__)</strong> is a special method that runs when an object is created.</p>
      <pre><code>class Student:
    # Class attribute (shared by all objects)
    university = "MIT"

    # Constructor - initializes instance attributes
    def __init__(self, name, age, grade):
        self.name = name      # Instance attributes
        self.age = age
        self.grade = grade

    # Instance method
    def display(self):
        return f"{self.name}, Age {self.age}, Grade {self.grade}"

# Creating objects (__init__ is called automatically)
s1 = Student("Alice", 20, "A")
s2 = Student("Bob", 22, "B")

print(s1.display())   # "Alice, Age 20, Grade A"
print(s1.university)  # "MIT" (class attribute)
print(s2.display())   # "Bob, Age 22, Grade B"</code></pre>
      <div class="exam-tip"><strong>Exam Tip:</strong> <code>self</code> refers to the current object instance. <code>__init__</code> is NOT the constructor itself — it's an initializer called after the object is created.</div>
    </div>
  </div>

  <div class="qa-block">
    <div class="qa-question">Q10: Explain inheritance and its types with examples.</div>
    <div class="qa-answer">
      <p><strong>Inheritance</strong> allows a class (child) to reuse attributes/methods of another class (parent).</p>
      <pre><code># Parent class
class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        return "..."

# Single Inheritance (one parent, one child)
class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"

# Multiple Inheritance
class Flyer:
    def fly(self):
        return "Flying..."

class Swimmer:
    def swim(self):
        return "Swimming..."

class Duck(Animal, Flyer, Swimmer):  # Multiple parents
    def speak(self):
        return "Quack!"

# Multilevel Inheritance
class Puppy(Dog):  # Dog -> Animal
    def speak(self):
        return super().speak() + " Yip!"

# Test
d = Dog("Buddy")
c = Cat("Whiskers")
duck = Duck("Donald")
p = Puppy("Max")

print(d.speak())    # "Woof!"
print(c.speak())    # "Meow!"
print(duck.fly())   # "Flying..."
print(p.speak())    # "Woof! Yip!"</code></pre>
      <p><strong>Types:</strong> Single (Dog→Animal), Multiple (Duck→Animal+Flyer+Swimmer), Multilevel (Puppy→Dog→Animal), Hierarchical (Dog, Cat → Animal).</p>
    </div>
  </div>

  <div class="qa-block">
    <div class="qa-question">Q11: What is polymorphism? Explain method overriding with example.</div>
    <div class="qa-answer">
      <p><strong>Polymorphism</strong> means "many forms" — the same method name can behave differently in different classes. <strong>Method overriding</strong> is when a child class redefines a parent's method.</p>
      <pre><code>class Shape:
    def area(self):
        return 0  # Default implementation

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):  # Overrides parent's area()
        return 3.14159 * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, w, h):
        self.w = w
        self.h = h
    def area(self):  # Overrides parent's area()
        return self.w * self.h

# Polymorphism in action
shapes = [Circle(5), Rectangle(4, 6), Shape()]

for shape in shapes:
    print(f"Area: {shape.area()}")
# Output:
# Area: 78.53975
# Area: 24
# Area: 0</code></pre>
      <p>Each class has its own <code>area()</code> implementation — this is polymorphism. Python automatically calls the correct method based on the object type.</p>
    </div>
  </div>

  <div class="qa-block">
    <div class="qa-question">Q12: Explain encapsulation and access modifiers in Python.</div>
    <div class="qa-answer">
      <p><strong>Encapsulation</strong> bundles data and methods together and restricts direct access to some components. Python uses naming conventions:</p>
      <pre><code>class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner          # Public: accessible anywhere
        self._branch = "Main"       # Protected: single underscore
        self.__balance = balance    # Private: double underscore (name mangling)

    # Getter - controlled access to private attribute
    def get_balance(self):
        return self.__balance

    # Setter - controlled modification
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return f"Deposited ${amount}. New balance: ${self.__balance}"
        return "Invalid amount"

acc = BankAccount("Alice", 1000)

print(acc.owner)          # "Alice" (public - OK)
print(acc._branch)        # "Main" (protected - works but discouraged)
# print(acc.__balance)    # AttributeError! (private - name mangling)
print(acc.get_balance())  # 1000 (via getter)
print(acc.deposit(500))   # "Deposited $500. New balance: $1500"

# Name mangling: _ClassName__attribute
print(acc._BankAccount__balance)  # 1500 (technically accessible but DON'T)</code></pre>
      <div class="exam-tip"><strong>Exam Tip:</strong> Python does NOT have strict private access like Java. Single underscore = "protected" (convention), Double underscore = "private" (name mangling).</div>
    </div>
  </div>

  <div class="qa-block">
    <div class="qa-question">Q13: Explain operator overloading with example of the Vector class.</div>
    <div class="qa-answer">
      <p><strong>Operator overloading</strong> lets you define how operators (+, *, ==, etc.) work with your custom objects using magic methods (dunder methods).</p>
      <pre><code>class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Overload + operator: v1 + v2
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    # Overload * operator: v1 * scalar
    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)

    # Overload == operator
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    # String representation for print()
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    # Length/magnitude for len()
    def __len__(self):
        return int((self.x ** 2 + self.y ** 2) ** 0.5)

v1 = Vector(2, 3)
v2 = Vector(4, 5)

v3 = v1 + v2       # Calls __add__
print(v3)          # Vector(6, 8)

v4 = v1 * 3        # Calls __mul__
print(v4)          # Vector(6, 9)

print(v1 == Vector(2, 3))  # True (calls __eq__)
print(len(v1))             # 3 (calls __len__: sqrt(4+9) ≈ 3.6 -> 3)</code></pre>
    </div>
  </div>

  <div class="qa-block">
    <div class="qa-question">Q14: Explain exception handling with try-except-else-finally and a custom exception.</div>
    <div class="qa-answer">
      <pre><code># Custom exception
class InsufficientFundsError(Exception):
    def __init__(self, balance, amount):
        super().__init__(f"Withdrawal ${amount} failed! Balance: ${balance}")
        self.balance = balance

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(balance, amount)
    return balance - amount

# Complete exception handling
try:
    balance = 100
    amount = int(input("Enter withdrawal amount: "))
    new_balance = withdraw(balance, amount)

except ValueError:
    print("Please enter a valid number!")

except InsufficientFundsError as e:
    print(e)  # "Withdrawal $200 failed! Balance: $100"

except Exception as e:
    print(f"Unexpected error: {e}")

else:
    print(f"Success! New balance: ${new_balance}")

finally:
    print("Transaction complete.")

# Sample run:
# Enter withdrawal amount: 200
# Withdrawal $200 failed! Balance: $100
# Transaction complete.</code></pre>
      <p><strong>Order:</strong> <code>try</code> -> <code>except</code> (specific first, general last) -> <code>else</code> (if no exception) -> <code>finally</code> (always runs).</p>
    </div>
  </div>

  <div class="qa-block">
    <div class="qa-question">Q15: Explain file handling in Python with examples of reading and writing.</div>
    <div class="qa-answer">
      <pre><code># WRITING to a file
with open("students.txt", "w") as f:
    f.write("Alice, A\\n")
    f.write("Bob, B\\n")
    f.write("Charlie, A\\n")
# File auto-closes after 'with' block

# READING from a file
with open("students.txt", "r") as f:
    # Method 1: Read all at once
    content = f.read()
    print(content)

    # Method 2: Read line by line
    f.seek(0)  # Go back to start
    for line in f:
        name, grade = line.strip().split(", ")
        print(f"{name} got {grade}")

# APPENDING to a file
with open("students.txt", "a") as f:
    f.write("Diana, A\\n")

# File modes:
# "r" - read (default)
# "w" - write (overwrites)
# "a" - append
# "r+" - read + write
# "b" - binary (use with other modes, e.g. "rb")</code></pre>
      <p><strong>Always use 'with' statement</strong> — it automatically closes the file even if an error occurs.</p>
    </div>
  </div>

  <!-- ============ UNIT 3 ============ -->
  <h3 style="margin-top:40px;">Unit 3: Libraries</h3>

  <div class="qa-block">
    <div class="qa-question">Q16: Compare NumPy arrays with Python lists. Why are NumPy arrays faster?</div>
    <div class="qa-answer">
      <table>
        <tr><th>Feature</th><th>Python List</th><th>NumPy Array</th></tr>
        <tr><td>Data type</td><td>Can mix types</td><td>Homogeneous (single type)</td></tr>
        <tr><td>Speed</td><td>Slow (Python loops)</td><td>Fast (C implementation, vectorized)</td></tr>
        <tr><td>Memory</td><td>High (stores object references)</td><td>Low (contiguous memory)</td></tr>
        <tr><td>Operations</td><td>Element-by-element loops</td><td>Vectorized (no loops needed)</td></tr>
        <tr><td>Math functions</td><td>Need manual loops</td><td>Built-in (sum, mean, std, etc.)</td></tr>
        <tr><td>Dimensions</td><td>1D by nature</td><td>n-dimensional</td></tr>
      </table>
      <pre><code>import numpy as np
import time

# WHY NUMPY IS FASTER
size = 1000000
py_list = list(range(size))
np_arr = np.arange(size)

# Python list - slow
start = time.time()
result = [x * 2 for x in py_list]
print(f"List time: {time.time() - start:.3f}s")

# NumPy array - ~50x faster
start = time.time()
result = np_arr * 2
print(f"NumPy time: {time.time() - start:.3f}s")</code></pre>
    </div>
  </div>

  <div class="qa-block">
    <div class="qa-question">Q17: Explain broadcasting in NumPy with a clear example.</div>
    <div class="qa-answer">
      <p><strong>Broadcasting</strong> allows NumPy to perform operations on arrays of different shapes by "stretching" the smaller array to match the larger one.</p>
      <pre><code>import numpy as np

# Example 1: Scalar + Array
a = np.array([1, 2, 3])
print(a + 10)   # [11, 12, 13]
# 10 is broadcast to [10, 10, 10]

# Example 2: 1D + 2D
mat = np.array([[1, 2, 3],
                [4, 5, 6]])
row = np.array([10, 20, 30])
print(mat + row)
# [[11, 22, 33],
#  [14, 25, 36]]
# row is broadcast to match mat's shape

# Example 3: Column + Row
col = np.array([[1], [2], [3]])  # shape (3, 1)
row = np.array([10, 20, 30])     # shape (1, 3)
result = col + row
# [[11, 21, 31],
#  [12, 22, 32],
#  [13, 23, 33]]
# Both are broadcast to shape (3, 3)

# Rules of Broadcasting:
# 1. Align shapes from right
# 2. Dimensions must match or one must be 1
# 3. Arrays with size 1 are stretched</code></pre>
    </div>
  </div>

  <div class="qa-block">
    <div class="qa-question">Q18: How do you create a Pandas DataFrame? Explain essential operations.</div>
    <div class="qa-answer">
      <pre><code>import pandas as pd
import numpy as np

# Creating DataFrame from dictionary
df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "Diana"],
    "Age": [20, 22, 21, 23],
    "Score": [85, 92, 78, 95],
    "Grade": ["A", "A", "B", "A"]
})

print(df.head(2))    # First 2 rows
print(df.info())     # Column types, non-null count
print(df.describe()) # Statistical summary

# Selecting data
print(df["Name"])                 # Single column
print(df[["Name", "Score"]])      # Multiple columns
print(df.iloc[0])                 # First row by index
print(df.loc[1])                  # Row with label 1

# Filtering
high_scorers = df[df["Score"] > 85]
print(high_scorers)

# Add new column
df["Passed"] = df["Score"] >= 80
print(df)

# GroupBy operation
avg_score = df.groupby("Grade")["Score"].mean()
print(avg_score)
# Grade
# A    90.666667
# B    78.000000</code></pre>
    </div>
  </div>

  <div class="qa-block">
    <div class="qa-question">Q19: How to create different plot types using Matplotlib? Provide examples.</div>
    <div class="qa-answer">
      <pre><code>import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)
y = np.sin(x)

# 1. LINE PLOT
plt.figure(figsize=(8, 4))
plt.plot(x, y, label="sin(x)", color="blue", linewidth=2)
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Sine Wave")
plt.legend()
plt.grid(True)
plt.show()

# 2. BAR CHART
categories = ["CS", "EE", "ME", "CE"]
students = [45, 38, 30, 25]
plt.bar(categories, students, color=["blue", "green", "red", "orange"])
plt.title("Students per Department")
plt.ylabel("Count")
plt.show()

# 3. SCATTER PLOT
height = np.random.normal(170, 10, 100)
weight = np.random.normal(70, 15, 100)
plt.scatter(height, weight, alpha=0.6, c="purple")
plt.xlabel("Height (cm)")
plt.ylabel("Weight (kg)")
plt.title("Height vs Weight")
plt.show()

# 4. HISTOGRAM
data = np.random.randn(1000)
plt.hist(data, bins=30, color="skyblue", edgecolor="black")
plt.title("Distribution of Data")
plt.show()</code></pre>
    </div>
  </div>

  <!-- ============ UNIT 4 ============ -->
  <h3 style="margin-top:40px;">Unit 4: Data Processing</h3>

  <div class="qa-block">
    <div class="qa-question">Q20: Explain different types of joins (merge) in Pandas with examples.</div>
    <div class="qa-answer">
      <pre><code>import pandas as pd

df1 = pd.DataFrame({
    "ID": [1, 2, 3],
    "Name": ["Alice", "Bob", "Charlie"]
})
df2 = pd.DataFrame({
    "ID": [1, 2, 4],
    "Score": [85, 92, 78]
})

# INNER JOIN - only matching IDs
inner = pd.merge(df1, df2, on="ID", how="inner")
#    ID     Name  Score
# 0   1    Alice     85
# 1   2      Bob     92

# LEFT JOIN - all from df1, matching from df2
left = pd.merge(df1, df2, on="ID", how="left")
#    ID     Name  Score
# 0   1    Alice   85.0
# 1   2      Bob   92.0
# 2   3  Charlie    NaN

# RIGHT JOIN - all from df2, matching from df1
right = pd.merge(df1, df2, on="ID", how="right")
#    ID     Name  Score
# 0   1    Alice     85
# 1   2      Bob     92
# 2   4      NaN     78

# OUTER JOIN - all records from both
outer = pd.merge(df1, df2, on="ID", how="outer")
#    ID     Name  Score
# 0   1    Alice   85.0
# 1   2      Bob   92.0
# 2   3  Charlie    NaN
# 3   4      NaN   78.0</code></pre>
    </div>
  </div>

  <div class="qa-block">
    <div class="qa-question">Q21: Explain the GroupBy mechanism in Pandas (Split-Apply-Combine) with example.</div>
    <div class="qa-answer">
      <p>The <strong>Split-Apply-Combine</strong> pattern:</p>
      <ol>
        <li><strong>Split</strong> data into groups based on criteria</li>
        <li><strong>Apply</strong> a function to each group independently</li>
        <li><strong>Combine</strong> results into a data structure</li>
      </ol>
      <pre><code>import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Dept": ["CS", "CS", "EE", "EE", "ME"],
    "Student": ["Alice", "Bob", "Charlie", "Diana", "Eve"],
    "Score": [85, 92, 78, 88, 95],
    "Hours": [20, 25, 18, 22, 30]
})

# Step 1: Split - group by Dept
grouped = df.groupby("Dept")

# Step 2 &amp; 3: Apply + Combine
print(grouped["Score"].mean())
# Dept
# CS    88.5
# EE    83.0
# ME    95.0

# Multiple aggregations
print(grouped["Score"].agg(["mean", "std", "min", "max"]))

# Different functions for different columns
print(grouped.agg({"Score": "mean", "Hours": "sum"}))

# Transform - same shape as original
df["Dept_Avg"] = grouped["Score"].transform("mean")
print(df)
#   Dept  Student  Score  Hours  Dept_Avg
# 0   CS    Alice     85     20      88.5
# 1   CS      Bob     92     25      88.5
# 2   EE  Charlie     78     18      83.0
# 3   EE    Diana     88     22      83.0
# 4   ME      Eve     95     30      95.0

# Filter groups
filtered = grouped.filter(lambda x: x["Score"].mean() > 85)
print(filtered)
#   Dept Student  Score  Hours
# 0   CS   Alice     85     20
# 1   CS     Bob     92     25
# 4   ME     Eve     95     30</code></pre>
    </div>
  </div>

  <div class="qa-block">
    <div class="qa-question">Q22: Write a complete data processing pipeline using Pandas (load, clean, transform, aggregate, export).</div>
    <div class="qa-answer">
      <pre><code>import pandas as pd
import numpy as np

# === COMPLETE DATA PIPELINE ===

# 1. LOAD data
df = pd.read_csv("sales_data.csv")
# Sample data structure:
# Date, Region, Product, Revenue, Cost, Units

# 2. CLEAN data
df.drop_duplicates(inplace=True)                       # Remove duplicates
df.dropna(subset=["Revenue", "Cost"], inplace=True)     # Remove rows with missing key data
df.fillna({"Units": df["Units"].median()}, inplace=True)  # Fill missing units with median

# 3. TRANSFORM data
df["Date"] = pd.to_datetime(df["Date"])                # Convert to datetime
df["Year"] = df["Date"].dt.year                        # Extract year
df["Month"] = df["Date"].dt.month                      # Extract month
df["Profit"] = df["Revenue"] - df["Cost"]              # Calculate profit
df["Profit_Margin"] = (df["Profit"] / df["Revenue"] * 100).round(2)  # Profit %

# 4. AGGREGATE data
summary = df.groupby(["Region", "Year"]).agg({
    "Revenue": ["sum", "mean"],
    "Profit": ["sum", "mean"],
    "Units": "sum",
    "Order_ID": "count"
}).round(2)

# Rename columns for clarity
summary.columns = ["Total_Revenue", "Avg_Revenue",
                   "Total_Profit", "Avg_Profit",
                   "Total_Units", "Order_Count"]

# 5. EXPORT results
summary.to_excel("sales_summary.xlsx")
summary.to_csv("sales_summary.csv")

print("Pipeline executed successfully!")
print(summary.head())</code></pre>
      <div class="exam-tip"><strong>Exam Tip:</strong> This type of pipeline question tests your understanding of the entire data workflow. Practice writing this from memory!</div>
    </div>
  </div>

  <div class="qa-block">
    <div class="qa-question">Q23: Explain pivot tables and cross-tabulation with examples.</div>
    <div class="qa-answer">
      <pre><code>import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Region": ["East", "East", "West", "West", "North"],
    "Product": ["A", "B", "A", "B", "A"],
    "Sales": [100, 150, 200, 120, 180],
    "Quarter": ["Q1", "Q2", "Q1", "Q2", "Q1"]
})

# PIVOT TABLE - reshape with aggregation
pivot = pd.pivot_table(df,
                       values="Sales",
                       index="Region",
                       columns="Product",
                       aggfunc=np.sum,
                       fill_value=0)
# Product    A    B
# Region
# East     100  150
# North    180    0
# West     200  120

# CROSS-TABULATION - frequency table
ct = pd.crosstab(index=df["Region"],
                 columns=df["Quarter"],
                 margins=True)
# Quarter  Q1  Q2  All
# Region
# East      1   1    2
# North     1   0    1
# West      1   1    2
# All       3   2    5

# Cross-tab with normalization (percentages)
ct_pct = pd.crosstab(index=df["Region"],
                     columns=df["Quarter"],
                     normalize="index")
# Shows proportion of each region's sales by quarter</code></pre>
    </div>
  </div>

  <div class="qa-block">
    <div class="qa-question">Q24: Explain how to handle missing data in Pandas.</div>
    <div class="qa-answer">
      <pre><code>import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "Diana"],
    "Age": [20, np.nan, 21, np.nan],
    "Score": [85, 92, np.nan, 88]
})

# DETECT missing values
print(df.isnull())           # Boolean mask (True = missing)
print(df.isnull().sum())     # Count of missing per column
# Age      2
# Score    1

# DROP missing values
df.dropna()                  # Drop rows with ANY missing
df.dropna(how="all")         # Drop rows where ALL values are missing
df.dropna(subset=["Score"])  # Drop only if Score is missing
df.dropna(axis=1)            # Drop columns with any missing

# FILL missing values
df["Age"].fillna(0)                            # Fill with 0
df["Age"].fillna(df["Age"].mean())             # Fill with column mean
df["Age"].fillna(df["Age"].median())           # Fill with column median
df["Age"].fillna(method="ffill")               # Forward fill (carry previous value)
df["Age"].fillna(method="bfill")               # Backward fill (carry next value)
df["Score"].interpolate()                      # Linear interpolation

# Example: fill Age with mean, Score with median
df["Age"].fillna(df["Age"].mean(), inplace=True)
df["Score"].fillna(df["Score"].median(), inplace=True)
print(df)
#      Name   Age  Score
# 0   Alice  20.0   85.0
# 1     Bob  20.5   92.0   # Age filled with mean
# 2 Charlie  21.0   88.0   # Score filled with median
# 3   Diana  20.5   88.0</code></pre>
    </div>
  </div>

</div>
""")

# Closing tags and JavaScript
w("""
</main>

<script>
function toggleUnit(header) {
  header.classList.toggle("active");
  var list = header.nextElementSibling;
  if (list.style.display === "none") {
    list.style.display = "block";
  } else {
    list.style.display = "none";
  }
}

function closeSidebar() {
  if (window.innerWidth <= 900) {
    document.querySelector(".sidebar").classList.remove("open");
  }
}

// Highlight active link in sidebar on scroll
document.addEventListener("DOMContentLoaded", function() {
  var sections = document.querySelectorAll(".section");
  var links = document.querySelectorAll(".sidebar .topic-list a");

  function onScroll() {
    var scrollPos = window.scrollY + 80;
    var currentId = "";
    sections.forEach(function(section) {
      var top = section.offsetTop;
      var height = section.offsetHeight;
      if (scrollPos >= top && scrollPos < top + height) {
        currentId = section.getAttribute("id");
      }
    });
    links.forEach(function(link) {
      link.classList.remove("active");
      if (link.getAttribute("href") === "#" + currentId) {
        link.classList.add("active");
        // Expand the parent unit group
        var parentList = link.closest(".topic-list");
        if (parentList) {
          parentList.style.display = "block";
          var header = parentList.previousElementSibling;
          if (header) header.classList.add("active");
        }
      }
    });
  }

  window.addEventListener("scroll", onScroll);
});
</script>

</body>
</html>
""")

print("Website generated successfully!")
print(f"File size: {os.path.getsize(os.path.join(ROOT, 'index.html'))} bytes")
