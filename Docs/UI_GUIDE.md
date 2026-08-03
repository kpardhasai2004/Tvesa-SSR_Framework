# UI Guide

A concise reference for Tvesa UI patterns, styling, and component design.

## 1. Styling System

Tvesa UI uses HTML helpers and CSS-friendly attributes.

- Prefer semantic classes.
- Keep style definitions in CSS files or frameworks.
- Use `attributes` dictionaries for accessibility.

Example:

```python
from tvesa import div, h1, TextNode

return div({"class": "page-header"}, [
    h1({}, [TextNode("Dashboard")])
])
```

## 2. Dashboard UI Patterns

### Card pattern

- Use reusable cards for grouped content.
- Keep header, body, and footer separate.
- Apply consistent spacing, border, and background tokens for both light and dark themes.

### Panel pattern

- Use panels for dashboards and settings pages.
- Keep actions and summaries visible.
- Combine metrics, activity lists, and recent records in a single, readable layout.

## 3. Theming

- Use CSS variables for surfaces such as panels, cards, pills, and inputs.
- Use `data-theme` attributes to drive light/dark state.
- Keep color, spacing, and typography consistent across the shell, cards, and navigation.
- Persist theme preference in the browser so the experience remains stable between visits.

Example pattern:

```python
attributes = {
    "data-theme": "dark",
    "style": "background: var(--panel-bg); color: var(--text-color);",
}
```

## 4. Layout Patterns

### Grid layout

Use CSS grid or flex layouts for responsive structure.

### Page layout

- Header
- Main content
- Sidebar / navigation
- Footer

The sample Flask and Django applications use a header with a theme switch, a left navigation area, and a main content column that hosts cards, metrics, and tables.

## 5. Component Design Principles

- Build small, reusable components.
- Keep props explicit and descriptive.
- Avoid embedding layout logic in deeply nested components.

## 6. HTML Helpers

Tvesa tag helpers simplify markup.

```python
from tvesa import button, p, ul, li

return button({"class": "btn btn-primary"}, [TextNode("Save")])
```

Helpers are shorthand for `Node` creation.

## 7. Accessibility Notes

- Use `aria-label`, `role`, and semantic tags.
- Keep focus order simple.
- Avoid inline event handlers where possible.
- Ensure text content is accessible to screen readers.

Example:

```python
button({"type": "button", "aria-label": "Close dialog"}, [TextNode("Close")])
```

## 8. Responsive Design

- Use responsive CSS classes.
- Keep content blocks flexible.
- Render mobile-first markup when possible.

## 9. Reusable UI Patterns

### Button components

Create shared button components with consistent props.

### Form groups

Standardize label/input pairs and error messaging.

## 10. Composition Guidelines

- Compose complex UIs from small building blocks.
- Use fragments to avoid unnecessary wrappers.
- Keep layout and content responsibilities separate.

## 11. Styling Best Practices

- Avoid inline styles inside `Node` attributes.
- Keep class names consistent and descriptive.
- Use utilities for spacing and layout.
- Reserve hydration metadata for interactive components only.

---

For implementation details, see [DEVELOPER_GUIDE.md](DEVELOPER_GUIDE.md).
For architecture guidance, see [ARCHITECTURE.md](ARCHITECTURE.md).
