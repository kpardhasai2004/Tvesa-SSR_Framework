"""Component tests."""
import pytest
from app.components.button import Button
from app.components.card import Card
from app.components.badge import Badge
from app.components.table import Table, TableColumn


class TestButton:
    """Button component tests."""

    def test_basic_button(self):
        """Test basic button rendering."""
        btn = Button("Click Me")
        html = btn.render()

        assert '<button' in html
        assert 'Click Me' in html
        assert 'btn-primary' in html

    def test_button_with_attributes(self):
        """Test button with custom attributes."""
        btn = Button("Submit", button_type="submit", variant="danger")
        html = btn.render()

        assert 'type="submit"' in html
        assert 'btn-danger' in html

    def test_disabled_button(self):
        """Test disabled button."""
        btn = Button("Disabled", disabled=True)
        html = btn.render()

        assert 'disabled' in html


class TestCard:
    """Card component tests."""

    def test_basic_card(self):
        """Test basic card rendering."""
        card = Card(title="Test Card", content="Card content")
        html = card.render()

        assert '<div class="card' in html
        assert 'Test Card' in html
        assert 'Card content' in html

    def test_card_with_footer(self):
        """Test card with footer."""
        card = Card(
            title="Test Card",
            content="Content",
            footer="Footer text"
        )
        html = card.render()

        assert 'card-footer' in html
        assert 'Footer text' in html


class TestBadge:
    """Badge component tests."""

    def test_basic_badge(self):
        """Test basic badge."""
        badge = Badge("Active")
        html = badge.render()

        assert '<span class="badge' in html
        assert 'Active' in html
        assert 'badge-primary' in html

    def test_badge_variant(self):
        """Test badge with variant."""
        badge = Badge("Success", variant="success")
        html = badge.render()

        assert 'badge-success' in html


class TestTable:
    """Table component tests."""

    def test_basic_table(self):
        """Test basic table rendering."""
        columns = [
            TableColumn("name", "Name"),
            TableColumn("email", "Email"),
        ]
        rows = [
            {"name": "John", "email": "john@example.com"},
            {"name": "Jane", "email": "jane@example.com"},
        ]

        table = Table(columns, rows)
        html = table.render()

        assert '<table class="table' in html
        assert '<thead>' in html
        assert '<tbody>' in html
        assert 'Name' in html
        assert 'John' in html

    def test_empty_table(self):
        """Test empty table."""
        columns = [TableColumn("name", "Name")]
        table = Table(columns, [])
        html = table.render()

        assert 'No data available' in html
