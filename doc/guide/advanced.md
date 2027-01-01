(advanced-features)=
# Advanced features

## HTML attributes

For pandoc flavor, HTML attributes can be added to various elements, including section headings:

<!-- pyprojkit-example-start test="test/test_examples.py::test_html_attributes" show="code" -->
```python
from mdforge import Attributes, Document, Ref, Section, Span

doc = Document()

# section with heading ID, classes, and custom attributes
my_section = Section(
    "Section with attributes",
    attributes=Attributes(
        html_id="my-section",
        css_classes=["class1", "class2"],
        attrs={"style": "color: blue;"},
    ),
)
doc += my_section

# span with attributes
my_section += Span(
    "Text with attributes",
    attributes=Attributes(html_id="my-span", css_classes="class1"),
)

# references to section, by object and by id
my_section += Ref(my_section, "See this section")
my_section += Ref("my-section")

doc.render_file("doc.md", flavor="pandoc")
```
<!-- pyprojkit-example-end -->

This is rendered as:

<!-- pyprojkit-example-start test="test/test_examples.py::test_html_attributes" show="text:doc.md" -->
```markdown
# Section with attributes {#my-section .class1 .class2 style="color: blue;"}

[Text with attributes]{#my-span .class1}

[See this section](#my-section)

[Section with attributes](#my-section)
```
<!-- pyprojkit-example-end -->

## Pandoc extensions

As MDForge is designed with pandoc compatibility in mind, it automatically tracks required pandoc extensions:

<!-- pyprojkit-example-start test="test/test_examples.py::test_pandoc_extensions" show="code" -->
```python
from mdforge import Attributes, Document, Section, Strikethrough

doc = Document()

# requires "header_attributes"
doc += Section("Section 1", attributes=Attributes(html_id="section-1"))

# requires "strikeout"
doc += Strikethrough("This text is struck through")

# get required pandoc extensions
extensions = doc.get_pandoc_extensions()
print(extensions)
```
<!-- pyprojkit-example-end -->

This prints:

<!-- pyprojkit-example-start test="test/test_examples.py::test_pandoc_extensions" show="stdout[python]" -->
<!-- fmt: off -->
```python
['header_attributes', 'strikeout']
```
<!-- fmt: on -->
<!-- pyprojkit-example-end -->
