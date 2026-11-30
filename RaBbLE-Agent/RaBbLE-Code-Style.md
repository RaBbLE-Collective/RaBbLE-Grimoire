# RaBbLE-Code-Style.md: code another reader can follow

> Rules 3 and 4 of `RaBbLE-Rules.md`, in full. Written for the reader who was not there: Mark, a new agent, a contributor after the
> public preview. Code that only its author can read is not finished.

## What to comment

| Where | Say | Not |
|---|---|---|
| Top of a file | what it is for, what calls it, the one idea needed to read it | a list of its functions |
| A function | what it does, the **units** and range of each argument, what it returns, what it must not be called from | its name in other words |
| A formula | the quantity it computes, the idea in words, where it comes from | the arithmetic read aloud |
| A number | what it is and why that value: measured, from a datasheet (which page), or chosen by eye | nothing |
| A struct field | unit and range, and who writes it when more than one task can | |
| Odd code | what breaks if it is tidied. Name the bug or session | "do not touch" |

A comment states why, or what the code cannot show. It never restates a line. It must be true: change it with the code, and delete it only when it stops being true.

## Names and shape

- A name carries the quantity: `angle_rad`, `radius_px`, `dt_s`, `level_q15`. One letter only for an index, or for a symbol the comment defines (`x, y` in a formula stated above).
- A number with a meaning is a named constant beside its reason. `0`, `1`, `2`, `0.5f` in plain arithmetic are fine.
- One statement a line. One declaration a line when it has an initialiser or a unit. Braces on every body.
- 100 columns, 120 at most.
- A block that needs a paragraph to explain is a function with a name. Split by idea, not by length.
- Name the stages of a calculation, instead of nesting them in one expression.

## C, for the Pocket

The firmware does fixed point, blending and geometry. For such code:

```c
/* Coverage of a pixel by a ring of half-width `half_px` centred on radius `r_px`.
 * dist_px is the pixel's distance from the centre. The edge is one pixel soft: coverage falls linearly from 1 to 0 over the
 * last pixel, which is the box filter's answer for an edge much flatter than a pixel, and needs no supersampling. */
static float ring_coverage(float dist_px, float r_px, float half_px)
{
    const float outside_px = fabsf(dist_px - r_px) - half_px;   /* how far past the edge: negative inside */
    return clampf(0.5f - outside_px, 0.0f, 1.0f);
}
```

- State the fixed-point format in the name or the type comment (`q8`, `q15`), the overflow bound where a product is formed, and the rounding.
- Colours: say the byte order and whether alpha is premultiplied.
- Angles: say the zero and the direction (the Orbit is radians clockwise from 12).
- Say which task or interrupt calls it, and whether it may block or allocate.
- Fast code may stay fast: keep it, and put the plain version of the idea in the comment above.

## A refactor for reading must prove it changed nothing

1. Comments only: `spells/code-lint.py same` compares each changed file with `HEAD` as its language reads it, comments removed (`--base <sha>^ --head <sha> <Member>` for a commit). In C, Python, Rust and bash a layout change passes too; in JavaScript and TypeScript, moving a line break does not.
2. Renames, named constants, split expressions: the compiled objects match (`spells/code-lint.py same --object`, Pocket C), or the host suite and golden renders pass and the commit says which.
3. Anything else is a change, not a refactor. Commit it apart.

## Other languages

Same table. Python: a module docstring with usage; a docstring on each function that is not obvious. Bash: the header block the spells have. Rust: `//!` for the file, `///` for an item. CSS: why a value, never what the property does. JS: JSDoc on exports with units.

Some comments are read by a running program, so changing them changes behaviour. Write a plain `#` comment instead of a docstring on a web route, a command or tool decorator and a pydantic model (the text is published in the API description or help), and take care in a module that uses `__doc__`. In a shell script that prints its own header, leave the header's lines as they are unless the help text is what you are changing. In Rust, `///` on a clap type is its `--help` text, and a code block in a doc comment is a test.
