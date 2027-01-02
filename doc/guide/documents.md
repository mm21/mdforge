(working-with-documents)=
# Working with documents

The `Document` class is the fundamental interface to create a Markdown document. It implements a [Composite pattern](https://en.wikipedia.org/wiki/Composite_pattern) wherein elements are composed using the `+=` operator:

<!-- pyprojkit-example-start test="test/test_examples.py::test_working_with_documents" show="code" -->
```python
from mdforge import BulletList, Document, Section

# create a document with frontmatter
doc = Document(frontmatter={"title": "My Document", "author": "Me"})

# create sections, automatically adding headings of the appropriate level
intro = Section("Introduction")
intro += "This is an introduction paragraph."

key_points = Section("Key Points")
key_points += BulletList(["Point 1", "Point 2", "Point 3"])

# add subsections for each point
key_points += [
    Section(
        "Point 1",
        elements=[
            "Elaboration on point 1:",
            BulletList(["Point 1-a", "Point 1-b"]),
        ],
    ),
    Section("Point 2", elements=["Elaboration on point 2."]),
    Section("Point 3", elements=["Elaboration on point 3."]),
]

# add sections to document
doc += [intro, key_points]

doc.render_file("doc.md", flavor="pandoc")
```
<!-- pyprojkit-example-end -->

This is rendered as:

<!-- pyprojkit-example-start test="test/test_examples.py::test_working_with_documents" show="text:doc.md" -->
```markdown
---
title: My Document
author: Me
---

# Introduction

This is an introduction paragraph.

# Key Points

- Point 1
- Point 2
- Point 3
<!-- end of list -->

## Point 1

Elaboration on point 1:

- Point 1-a
- Point 1-b
<!-- end of list -->

## Point 2

Elaboration on point 2.

## Point 3

Elaboration on point 3.
```
<!-- pyprojkit-example-end -->

Note the following observations:

- Headings are created from section titles; content belonging to a heading is placed in its section
- Sections can be nested in other sections, with optional titles
- Heading levels for sections are automatically set by their placement in the hierarchy; see [Heading levels](#heading-levels)
- Strings added to a document or section via `+=` are treated as raw text
- A comment is placed at the end of each list; this disambiguates the end of one list and the start of the next, in case there are no other elements in between

(heading-levels)=
## Heading levels

By default (`level=None`), the level of a section is relative to the render root: the element on which `render()` is called. The render root is level 1 and each nested section is one level deeper.

As a result, a section rendered by itself is a self-contained tree starting at level 1, even if it's also placed in a document.

To generate a fragment to be placed in a larger document, pass an explicit `level`. Explicit levels are invariant of placement, and nested sections are relative to it:

<!-- pyprojkit-example-start test="test/test_examples.py::test_heading_levels" show="code" -->
```python
from mdforge import Section

fragment = Section("Fragment", level=3, elements=Section("Subsection"))

print(fragment.render(flavor="pandoc"))
```
<!-- pyprojkit-example-end -->

This is rendered as:

<!-- pyprojkit-example-start test="test/test_examples.py::test_heading_levels" show="stdout[markdown]" -->
```markdown
### Fragment

#### Subsection
```
<!-- pyprojkit-example-end -->

When an element with an explicit level is rendered as part of a larger tree, its level is checked against its placement:

- A level not nested in the containing level, e.g. `level=1` in a level-1 section, raises `RenderError`
- A level which skips levels, e.g. `level=3` in a level-1 section, issues `RenderWarning`
