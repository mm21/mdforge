(getting-started)=
# Getting started

First, install using pip:

```bash
pip install mdforge
```

Create your first Markdown document:

<!-- pyprojkit-example-start test="test/test_examples.py::test_getting_started" show="code" -->
```python
from mdforge import Document, Paragraph, Section, Strong

# create a document
doc = Document()

# add elements
doc += Section(
    "My first MDForge document",
    elements=Paragraph("Hello, ", Strong("world"), "!"),
)

# render pandoc-flavored Markdown document to a file
doc.render_file("doc.md", flavor="pandoc")
```
<!-- pyprojkit-example-end -->

This is rendered as:

<!-- pyprojkit-example-start test="test/test_examples.py::test_getting_started" show="text:doc.md" -->
```markdown
# My first MDForge document

Hello, **world**!
```
<!-- pyprojkit-example-end -->
