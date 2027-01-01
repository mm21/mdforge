"""
Examples used in readme.
"""

from pytest import FixtureRequest, mark
from pytest_powerpack import ComparisonFiles

from .conftest import check_example


@mark.example
@mark.powerpack_compare_file("doc.md")
def test_getting_started(
    request: FixtureRequest, powerpack_comparison_files: ComparisonFiles
):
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

    # example: off
    check_example(doc, request, powerpack_comparison_files)


@mark.example
@mark.powerpack_compare_file("doc.md")
def test_working_with_documents(
    request: FixtureRequest, powerpack_comparison_files: ComparisonFiles
):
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

    # example: off
    check_example(doc, request, powerpack_comparison_files)


@mark.example
@mark.powerpack_compare_file("doc.md")
def test_formatting(
    request: FixtureRequest, powerpack_comparison_files: ComparisonFiles
):

    from mdforge import Document, Emph, Paragraph, Strikethrough, Strong, Underline

    doc = Document()

    # basic formatting
    doc += Strong("Bold text")
    doc += Emph("Italicized text")
    doc += Strikethrough("Strikethrough text")
    doc += Underline("Underlined text")

    # combined formatting
    doc += Strong(Emph("Bold and italicized text"))

    # mixed formatting in a paragraph, automatically putting spaces between elements
    doc += Paragraph(
        "Normal text with",
        Strong("bold"),
        "and",
        Emph("italic"),
        "segments.",
        auto_space=True,
    )

    doc.render_file("doc.md", flavor="pandoc")

    # example: off
    check_example(doc, request, powerpack_comparison_files)


@mark.example
@mark.powerpack_compare_file("doc.md")
def test_lists(request: FixtureRequest, powerpack_comparison_files: ComparisonFiles):
    from mdforge import (
        BulletList,
        DefinitionItem,
        DefinitionList,
        Document,
        ListItem,
        NumberedList,
    )

    doc = Document()

    # bullet list
    doc += BulletList(["Item 1", "Item 2", "Item 3"])

    # numbered list
    doc += NumberedList(["First", "Second", "Third"])

    # definition list
    doc += DefinitionList(
        [
            DefinitionItem("Term A", "Definition A"),
            DefinitionItem("Term B", ["Definition B1", "Definition B2"]),
        ],
        compact=True,
    )

    # nested lists
    doc += BulletList(
        [
            "Item 1",
            ListItem(
                "Item 2",
                [
                    "Item 2-1",
                    "Item 2-2",
                ],
            ),
        ]
    )

    # mixed nested lists
    doc += BulletList(
        [
            "Item 1",
            ListItem(
                "Item 2",
                NumberedList(
                    [
                        "Item 2-1",
                        "Item 2-2",
                    ]
                ),
            ),
        ]
    )

    doc.render_file("doc.md", flavor="pandoc")

    # example: off
    check_example(doc, request, powerpack_comparison_files)


@mark.example
@mark.powerpack_compare_file("doc.md")
def test_tables(request: FixtureRequest, powerpack_comparison_files: ComparisonFiles):
    from mdforge import BlockContainer, BulletList, Cell, Document, Table

    doc = Document()

    # simple table
    doc += Table(
        [
            ["Cell 1-1", "Cell 1-2"],
            ["Cell 2-1", "Cell 2-2"],
        ]
    )

    # table with alignment
    doc += Table(
        [["Cell 1", "Cell 2", "Cell 3"]],
        align=["left", "center", "right"],
    )

    # table with header and footer (needs block=True)
    doc += Table(
        [["Cell 1", "Cell 2"]],
        header=["Header 1", "Header 2"],
        footer=["Footer 1", "Footer 2"],
        block=True,
    )

    # table with row and column spanning (needs block=True)
    doc += Table(
        [
            ["Cell 1-1", "Cell 1-2", "Cell 1-3"],
            ["Cell 2-1", "Cell 2-2", "Cell 2-3"],
        ],
        header=[
            [Cell("Column 1", rspan=2), Cell("Columns 2 & 3", cspan=2)],
            [Cell("Column 2"), Cell("Column 3")],
        ],
        block=True,
    )

    # table with each cell wrapped in an explicit paragraph if it doesn't
    # already contain block content (needs block=True)
    doc += Table(
        [
            [
                BlockContainer(
                    "This text is implicitly wrapped in a paragraph",
                    BulletList(["Item 1", "Item 2"]),
                ),
                "Cell 2",
                "Cell 3",
            ]
        ],
        align=["left", "center", "right"],
        block=True,
        loose=True,
    )

    # table with character widths
    doc += Table(
        [["Short text", "This is longer text that will be wrapped"]],
        widths=[15, 20],
    )

    # table with percentage widths
    doc += Table(
        [["25% width", "75% width"]],
        widths_pct=[25, 75],
    )

    doc.render_file("doc.md", flavor="pandoc")

    # example: off
    check_example(doc, request, powerpack_comparison_files)


@mark.example
@mark.powerpack_compare_file("doc.md")
def test_images(request: FixtureRequest, powerpack_comparison_files: ComparisonFiles):
    from mdforge import BlockImage, Document, InlineImage, Paragraph

    doc = Document()

    # inline image in a paragraph
    doc += Paragraph(
        "Here is an inline image",
        InlineImage("./image.png", alt_text="Inline image"),
        "in a paragraph.",
        auto_space=True,
    )

    # block image with caption and alignment
    doc += BlockImage("./image.png", caption="Block image", align="center")

    doc.render_file("doc.md", flavor="pandoc")

    # example: off
    check_example(doc, request, powerpack_comparison_files)


@mark.example
def test_standalone():
    from mdforge import InlineContainer, Strong

    element = InlineContainer("This is a ", Strong("test element"))

    print(element.render(flavor="pandoc"))

    # example: off
    assert element.render(flavor="pandoc") == "This is a **test element**"


@mark.example
@mark.powerpack_compare_file("doc.md")
def test_html_attributes(
    request: FixtureRequest, powerpack_comparison_files: ComparisonFiles
):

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

    # example: off
    check_example(doc, request, powerpack_comparison_files)


@mark.example
def test_pandoc_extensions():
    from mdforge import Attributes, Document, Section, Strikethrough

    doc = Document()

    # requires "header_attributes"
    doc += Section("Section 1", attributes=Attributes(html_id="section-1"))

    # requires "strikeout"
    doc += Strikethrough("This text is struck through")

    # get required pandoc extensions
    extensions = doc.get_pandoc_extensions()
    print(extensions)

    # example: off
    assert extensions == ["header_attributes", "strikeout"]


@mark.example
def test_heading_levels():
    from mdforge import Section

    fragment = Section("Fragment", level=3, elements=Section("Subsection"))

    print(fragment.render(flavor="pandoc"))

    # example: off
    assert fragment.render(flavor="pandoc") == "### Fragment\n\n#### Subsection"
