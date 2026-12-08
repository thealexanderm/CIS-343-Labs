# Lab 6 Report

<p>Author: Alexander Mulder<br>
Institution: Grand Valley State University <br>
Course and Section: CIS 343-01<p>

## If and While Statements

### Code Examples

#### If Statement

```bash
sea verdadero;
si (5 > 10) {
    verdadero = 5;
}
sino {
    verdadero = 10;
}
imp verdadero;
```

Output:

```bash
10
None
```

#### While Loop

```bash
sea i = 0;
mientras (i<10) {
    imp i;
    i = i + 1;
}
```

Output:

```bash
1
2
3
4
5
6
7
8
9
None
```

### Explanation of Variable Declaration as Body

I return an error if a variable declaration is used as the body of an if statement without braces.

#### Code Example

```bash
si (5 < 10) sea resulto = 10;
```

Output:

```bash
[línea 1] Error en 'sea': Se esperaba una expresión.
```

### Explanation of Handling Dangling Else

I handle the "dangling else problem" in the same way as Lox. For this reason, the else statement is grouped with the nearest if statement. The if statement looks for an else before returning, so the innermost call to a nested series will use the else before returning to the outer if statements.

#### Code Example

```bash
sea resulto = "start";
si (resulto = "start") {
    resulto = "outer if";
    si (resulto == "inner if") {
        imp resulto;
    }
    sino {
        resulto = "inner else";
        imp resulto;
    }
}
sino {
    resulto = "outer else";
    imp resulto;
}

si (resulto == nulo) {
    resulto = "outer if 2";
    si (resulto == "inner if 2") {
        imp resulto;
    }
    sino {
        resulto = "inner else 2";
        imp resulto;
    }
}
sino {
    resulto = "outer else 2";
    imp resulto;
}
```

Output:

```bash
inner else
outer else 2
None
```

### Examples of Syntax Errors with Parantheses

#### While Missing Right Paranthesis

```bash
sea i = 0;
mientras (i<10 {
    imp i;
    i = i + 1;
}
```

Output:

```bash
[línea 2] Error en '{': Se espera ')' después de la condición.
[línea 5] Error en '}': Se esperaba una expresión.
```

#### While Missing Left Paranthesis

```bash
sea i = 0;
mientras i<10) {
    imp i;
    i = i + 1;
}
```

Output:

```bash
[línea 2] Error en 'i': Se espera '(' después de 'mientras'.
[línea 5] Error en '}': Se esperaba una expresión.
```

#### If Missing Right Paranthesis

```bash
sea verdadero;
si (5 > 10 {
    verdadero = 5;
}
sino {
    verdadero = 10;
}
imp verdadero;
```

Output:

```bash
[línea 2] Error en '{': Se espera ')' después de la condición de si.
[línea 4] Error en '}': Se esperaba una expresión.
[línea 7] Error en '}': Se esperaba una expresión.
```

#### If Missing Left Paranthesis

```bash
sea verdadero;
si 5 > 10) {
    verdadero = 5;
}
sino {
    verdadero = 10;
}
imp verdadero;
```

Output:

```bash
[línea 2] Error en '5': Se espera '(' después de 'si'.
[línea 4] Error en '}': Se esperaba una expresión.
[línea 7] Error en '}': Se esperaba una expresión.
```

## For Statements via Desugaring

### Code Examples

```bash
sea a = 0;
sea temp;

desde (sea b = 1; a < 10000; b = temp + b) {
    imp a;
    temp = a;
    a = b;
}
```

Output:

<img src="../test/lab6/for-test-output.png" width="800">

### Parsing Code

```python
def forStatement(self):
    self.consume(t.PAR_IZQ, "Se espera '(' después de 'desde'.")
    if self.match([t.PUNTO_Y_COMA]):
        initializer = None
    elif self.match([t.SEA]):
        initializer = self.varDeclaration()
    else:
        initializer = self.expressionStatement()

    condition = None
    if not self.check(t.PUNTO_Y_COMA):
        condition = self.expression()
    self.consume(t.PUNTO_Y_COMA, "Se espera ';' después de la condición.")

    increment = None
    if not self.check(t.PAR_DER):
        increment = self.expression()
    self.consume(t.PAR_DER, "Se espera ')' después de las frases de desde.")

    body = self.statement()

    if increment is not None:
        body = Block([body, Expression(increment)])

    if condition is None:
        condition = Literal(True)
    body = While(condition, body)

    if initializer is not None:
        body = Block([initializer, body])

    return body
```

### Desugaring Explanation and Implementation

Desugaring is when you take a piece of "syntactic sugar" and implement it in ways in which the interpreter is already familiar. For example, a for loop can be written as a while loop with some variable on the outside. It is much easier for the programmer and for readability to be able to write a for loop rather than the while loop every time. For this reason, we implement the for loop as syntactic sugar, but then we need to desugar it to actually implement it for our interpreter. This is done by making it the while loop on the backend since the interpreter already knows while loops.

### Examples of Syntax Errors with Parantheses

#### Missing Right Paranthesis

```bash
sea a = 0;
sea temp;

desde (sea b = 1; a < 10000; b = temp + b {
    imp a;
    temp = a;
    a = b;
}
```

Output:

```bash
[línea 4] Error en '{': Se espera ')' después de las frases de desde.
[línea 8] Error en '}': Se esperaba una expresión.
```

#### Missing Left Paranthesis

```bash
sea a = 0;
sea temp;

desde sea b = 1; a < 10000; b = temp + b) {
    imp a;
    temp = a;
    a = b;
}
```

Output:

```bash
[línea 4] Error en 'sea': Se espera '(' después de 'desde'.
[línea 4] Error en ')': Se espera ';' después del valor.
[línea 8] Error en '}': Se esperaba una expresión.
```

## Logical Operators Example

```bash
sea a = 1;
sea b = nulo;
sea c = 2;

imp a o b;
imp b o a;
imp a o c;
imp c o a;
imp a y c;
imp a y b;
imp b y a;
```

Output:

```bash
1
1
1
2
2
nulo
nulo
None
```