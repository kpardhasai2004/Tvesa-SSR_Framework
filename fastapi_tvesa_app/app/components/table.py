"""Table component - Tvesa implementation."""
from typing import Optional, List, Dict, Any, Callable
from app.components.base import BaseComponent
from tvesa.core.node import ElementNode, TextNode, Node


class TableColumn(BaseComponent):
    """Table column definition component."""

    def render_header(self) -> ElementNode:
        """Render column header."""
        label = self.get_prop("label", "")
        sortable = self.get_prop("sortable", False)
        classes = self.get_prop("classes", "")

        all_classes = self.get_classes(
            "table-header",
            classes,
            sortable="sortable" if sortable else "",
        )

        return ElementNode(
            "th",
            attributes={"class": all_classes},
            children=[TextNode(str(label))],
        )

    def render_cell(self, row: Dict[str, Any]) -> ElementNode:
        """Render table cell."""
        key = self.get_prop("key")
        classes = self.get_prop("classes", "")
        render_fn = self.get_prop("render_fn")

        value = row.get(key, "")

        if render_fn and callable(render_fn):
            value = render_fn(value, row)
        else:
            value = str(value) if value else ""

        all_classes = self.get_classes("table-cell", classes)

        return ElementNode(
            "td",
            attributes={"class": all_classes},
            children=[TextNode(str(value))],
        )


class Table(BaseComponent):
    """Data table component."""

    def render(self) -> ElementNode:
        """Render table as Tvesa component."""
        columns = self.get_prop("columns", [])
        rows = self.get_prop("rows", [])
        classes = self.get_prop("classes", "")
        striped = self.get_prop("striped", True)
        hover = self.get_prop("hover", True)
        responsive = self.get_prop("responsive", True)

        table_classes = [
            "table",
            *([f"table-{k}" for k, v in {
                "striped": striped,
                "hover": hover,
                "responsive": responsive,
            }.items() if v]),
            classes,
        ]

        all_table_classes = " ".join(filter(None, table_classes))

        # Build header
        header_cells: List[Node] = []
        for col in columns:
            if isinstance(col, dict):
                header_cells.append(TableColumn(**col).render_header())
            elif isinstance(col, TableColumn):
                header_cells.append(col.render_header())

        header = ElementNode(
            "thead",
            children=[
                ElementNode(
                    "tr",
                    children=header_cells,
                )
            ],
        )

        # Build body rows
        body_rows: List[Node] = []

        if rows:
            for row in rows:
                row_cells: List[Node] = []
                for col in columns:
                    if isinstance(col, dict):
                        col_obj = TableColumn(**col)
                        row_cells.append(col_obj.render_cell(row))
                    elif isinstance(col, TableColumn):
                        row_cells.append(col.render_cell(row))

                body_rows.append(
                    ElementNode(
                        "tr",
                        children=row_cells,
                    )
                )
        else:
            # Empty state
            colspan = len(columns)
            body_rows.append(
                ElementNode(
                    "tr",
                    children=[
                        ElementNode(
                            "td",
                            attributes={
                                "colspan": str(colspan),
                                "class": "table-empty",
                            },
                            children=[TextNode("No data available")],
                        )
                    ],
                )
            )

        body = ElementNode(
            "tbody",
            children=body_rows,
        )

        # Build table
        table = ElementNode(
            "table",
            attributes={"class": all_table_classes},
            children=[header, body],
        )

        return ElementNode(
            "div",
            attributes={"class": "table-container"},
            children=[table],
        )
