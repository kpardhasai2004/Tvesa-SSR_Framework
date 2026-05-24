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

## 2. UI Patterns

### Card pattern

- Use reusable cards for grouped content.
- Keep header, body, and footer separate.

### Panel pattern

- Use panels for dashboards and settings pages.
- Keep actions and summaries visible.

## 3. Theming

- Use theme-specific class names such as `theme-dark`.
- Use `data-` attributes for variant state.
- Keep color, spacing, and typography in CSS.

## 4. Layout Patterns

### Grid layout

Use CSS grid or flex layouts for responsive structure.

### Page layout

- Header
- Main content
- Sidebar / navigation
- Footer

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
