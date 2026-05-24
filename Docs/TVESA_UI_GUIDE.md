# Tvesa UI Application Development Guide

A comprehensive guide for building modern UI applications with Tvesa and FastAPI.

## Table of Contents

1. [Overview](#overview)
2. [Project Structure](#project-structure)
3. [Core Concepts](#core-concepts)
4. [Creating Components](#creating-components)
5. [Building Pages](#building-pages)
6. [Rendering HTML](#rendering-html)
7. [Layouts & Templates](#layouts--templates)
8. [Best Practices](#best-practices)
9. [Common Patterns](#common-patterns)
10. [Troubleshooting](#troubleshooting)

---

## Overview

Tvesa is a Python-based UI rendering framework that:
- Builds component trees that render to HTML
- Integrates seamlessly with FastAPI
- Provides server-side rendering for modern web applications
- Separates concerns between components and page logic

### Key Components

- **Node System**: `ElementNode`, `TextNode`, `Fragment` for tree representation
- **Component Base**: `Component` class for creating reusable UI components
- **Renderer**: Converts node trees to HTML strings
- **FastAPI Integration**: Serves rendered pages over HTTP

---

## Project Structure

```
fastapi_tvesa_app/
├── app/
│   ├── main.py                 # FastAPI app & routes
│   ├── components/             # Reusable UI components
│   │   ├── base.py            # BaseComponent class
│   │   ├── navbar.py          # Navigation components
│   │   ├── card.py            # Card components
│   │   ├── button.py          # Button components
│   │   ├── table.py           # Table components
│   │   └── ...
│   ├── pages/                  # Page implementations
│   │   ├── dashboard.py       # Dashboard page
│   │   ├── analytics.py       # Analytics page
│   │   ├── profile.py         # Profile page
│   │   ├── settings.py        # Settings page
│   │   └── ...
│   ├── layouts/                # Layout templates
│   │   ├── base.py            # Base HTML layout
│   │   └── dashboard_layout.py # Dashboard layout
│   ├── static/                 # CSS, JS assets
│   ├── config/
│   │   └── settings.py        # Configuration
│   └── services/              # Business logic
├── tvesa/                       # Tvesa core framework
│   ├── core/
│   │   ├── component.py       # Component base class
│   │   ├── node.py            # Node classes
│   │   ├── renderer.py        # HTML renderer
│   │   └── ...
│   └── ...
```

---

## Core Concepts

### Node Tree

Tvesa uses a tree structure of nodes to represent UI:

```python
from tvesa.core.node import ElementNode, TextNode

# Create an HTML element
button = ElementNode(
    "button",
    attributes={"class": "btn btn-primary"},
    children=[TextNode("Click Me")]
)
```

### Components

Components are Python classes that return node trees:

```python
from tvesa.core.component import Component
from tvesa.core.node import ElementNode, TextNode

class MyButton(Component):
    def render(self):
        label = self.props.get("label", "Button")
        return ElementNode(
            "button",
            attributes={"class": "btn"},
            children=[TextNode(label)]
        )

# Usage
button = MyButton(label="Submit")
button()  # Returns the node tree
```

### Rendering

Convert node trees to HTML strings:

```python
from tvesa.core.renderer import render

button = MyButton(label="Submit")
html = render(button())  # Returns: <button class="btn">Submit</button>
```

---

## Creating Components

### BaseComponent Class

Always extend `BaseComponent` for utility methods:

```python
from app.components.base import BaseComponent
from tvesa.core.node import ElementNode, TextNode

class Card(BaseComponent):
    """Reusable card component."""
    
    def render(self):
        title = self.get_prop("title", "Card")
        content = self.get_prop("content", "")
        
        all_classes = self.get_classes(
            "card",
            self.get_prop("classes", "")
        )
        
        return ElementNode(
            "div",
            attributes={"class": all_classes},
            children=[
                ElementNode(
                    "div",
                    attributes={"class": "card-header"},
                    children=[ElementNode("h3", children=[TextNode(title)])]
                ),
                ElementNode(
                    "div",
                    attributes={"class": "card-body"},
                    children=[TextNode(content)]
                )
            ]
        )

# Usage
card = Card(title="My Card", content="Card content here")
```

### BaseComponent Helper Methods

```python
class MyComponent(BaseComponent):
    def render(self):
        # Get props with defaults
        value = self.get_prop("value", "default")
        
        # Build class strings conditionally
        classes = self.get_classes(
            "base-class",
            "extra-class",
            active="active" if some_condition else ""
        )
        
        # Create elements easily
        element = self.create_element(
            "div",
            attrs={"class": classes},
            children=[TextNode(value)]
        )
        
        return element
```

---

## Building Pages

### Simple Page Structure

```python
from app.layouts.dashboard_layout import dashboard_layout, render_dashboard_card

def render_my_page(username: str = "User") -> str:
    """
    Render page with content.
    
    Args:
        username: Current user's username
        
    Returns:
        HTML string
    """
    # Build content as HTML strings
    content = f"""
    <div class="page-container">
        <h1>Welcome, {username}</h1>
        
        {render_dashboard_card(
            title='Card Title',
            content='<p>Card content here</p>'
        )}
    </div>
    """
    
    # Use layout to wrap content
    return dashboard_layout(
        title="My Page",
        content=content,
        username=username,
        current_page="my-page"
    )
```

### Page with Components

```python
from app.layouts.dashboard_layout import dashboard_layout, render_dashboard_card
from tvesa.core.renderer import render

def render_advanced_page(username: str = "User") -> str:
    # Build components
    card1 = Card(title="Card 1", content="Content 1")
    card2 = Card(title="Card 2", content="Content 2")
    
    # Render to HTML
    card1_html = render(card1())
    card2_html = render(card2())
    
    content = f"""
    <div class="cards-container">
        {card1_html}
        {card2_html}
    </div>
    """
    
    return dashboard_layout(
        title="Advanced Page",
        content=content,
        username=username,
        current_page="advanced"
    )
```

---

## Rendering HTML

### Critical: Always Render Components Before String Interpolation

**❌ WRONG - Components render as Python repr():**
```python
content = f"""
    {navbar.render()}
"""
# Output: ElementNode(tag='nav', attributes=..., children=[...])
```

**✅ CORRECT - Render to HTML first:**
```python
from tvesa.core.renderer import render

navbar_html = render(navbar())
content = f"""
    {navbar_html}
"""
# Output: <nav class="navbar">...</nav>
```

### Component Calling Convention

Components must be called with `()` to execute their `render()` method:

```python
component = MyComponent(prop1="value")
node_tree = component()  # Calls __call__() which executes render()
html = render(node_tree)
```

### Handling String Quotes in f-Strings

**Problem:** Triple quotes in f-strings cause parsing errors

```python
# ❌ WRONG - Triple quotes inside f-string
content = f"""
    {render_dashboard_card(
        title='Title',
        content='''
        <div>Content</div>
        '''
    )}
"""
```

**Solution:** Build HTML as variables first

```python
# ✅ CORRECT - Build HTML outside f-string
card_content = '<div>Content</div>'
card_html = render_dashboard_card(
    title='Title',
    content=card_content
)

content = f"""
    {card_html}
"""
```

---

## Layouts & Templates

### Dashboard Layout

The `dashboard_layout()` function wraps pages with navbar, sidebar, and footer:

```python
from app.layouts.dashboard_layout import dashboard_layout

def render_page(username: str = "User") -> str:
    content = "<h1>Page Content</h1>"
    
    return dashboard_layout(
        title="Page Title",           # Browser title
        content=content,               # Main page HTML
        username=username,             # User name for navbar
        current_page="page-id",        # For active nav item
        extra_css=""                   # Optional CSS
    )
```

### Custom Layouts

Create custom layouts by extending base templates:

```python
def custom_layout(
    title: str,
    content: str,
    sidebar: str = "",
    footer: bool = True
) -> str:
    """Custom layout with optional sidebar."""
    
    sidebar_html = f"""
    <aside class="sidebar">
        {sidebar}
    </aside>
    """ if sidebar else ""
    
    footer_html = """
    <footer>© 2024 My App</footer>
    """ if footer else ""
    
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>{title}</title>
        <link rel="stylesheet" href="/static/css/style.css">
    </head>
    <body>
        <main>
            {sidebar_html}
            <div class="content">
                {content}
            </div>
        </main>
        {footer_html}
    </body>
    </html>
    """
```

---

## Best Practices

### 1. **Component Responsibilities**

- **Components** = Small, reusable UI pieces (buttons, cards, inputs)
- **Pages** = Combine components and content for full pages
- **Layouts** = Wrap pages with chrome (navbar, sidebar, footer)

```python
# Good structure
Button component → Card component → Dashboard page → Layout
```

### 2. **Props and Configuration**

Always use `get_prop()` with defaults:

```python
class Button(BaseComponent):
    def render(self):
        label = self.get_prop("label", "Button")
        variant = self.get_prop("variant", "primary")
        disabled = self.get_prop("disabled", False)
        
        classes = self.get_classes(
            f"btn btn-{variant}",
            disabled="disabled" if disabled else ""
        )
        
        return ElementNode("button", attributes={"class": classes}, ...)
```

### 3. **Avoid Circular Imports**

Use absolute imports and organize carefully:

```python
# ✅ Good
from app.components.base import BaseComponent
from app.layouts.dashboard_layout import dashboard_layout

# ❌ Avoid
from . import BaseComponent  # Can cause circular imports
```

### 4. **HTML Over Components for Simple Content**

For simple HTML, use strings instead of components:

```python
# ✅ Simple and clear
content = '<div class="metric"><strong>1,234</strong></div>'

# ❌ Overengineered
metric = MetricComponent(value="1,234")
content = render(metric())
```

### 5. **Naming Conventions**

Avoid naming conflicts with imports:

```python
# ❌ WRONG - Naming conflict
from app.pages import settings as settings_page
from app.config.settings import settings

# ✅ CORRECT - Clear names
from app.config.settings import settings as app_settings
from app.pages.settings import render_settings_page
```

### 6. **FastAPI Route Functions**

Keep route handlers simple and focused:

```python
@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard_page(request: Request) -> str:
    """Render dashboard page."""
    user = getattr(request.state, "user", None)
    if not user:
        return JSONResponse(status_code=401, content={"detail": "Unauthorized"})
    
    username = user.get("username", "User")
    return render_dashboard_page(username=username)
```

---

## Common Patterns

### Pattern 1: Modal/Dialog Component

```python
class Modal(BaseComponent):
    def render(self):
        title = self.get_prop("title", "Modal")
        content = self.get_prop("content", "")
        
        return ElementNode(
            "div",
            attributes={"class": "modal"},
            children=[
                ElementNode(
                    "div",
                    attributes={"class": "modal-content"},
                    children=[
                        ElementNode("h2", children=[TextNode(title)]),
                        ElementNode("p", children=[TextNode(content)]),
                        ElementNode("button", children=[TextNode("Close")])
                    ]
                )
            ]
        )
```

### Pattern 2: List/Table Component

```python
class ItemList(BaseComponent):
    def render(self):
        items = self.get_prop("items", [])
        
        item_elements = [
            ElementNode(
                "li",
                children=[TextNode(item)]
            )
            for item in items
        ]
        
        return ElementNode(
            "ul",
            children=item_elements
        )
```

### Pattern 3: Form Component

```python
class Form(BaseComponent):
    def render(self):
        fields = self.get_prop("fields", [])
        submit_text = self.get_prop("submit_text", "Submit")
        
        field_elements = [
            ElementNode(
                "div",
                attributes={"class": "form-group"},
                children=[
                    ElementNode("label", children=[TextNode(field["label"])]),
                    ElementNode("input", attributes={
                        "type": field.get("type", "text"),
                        "name": field["name"]
                    })
                ]
            )
            for field in fields
        ]
        
        field_elements.append(
            ElementNode("button", children=[TextNode(submit_text)])
        )
        
        return ElementNode("form", children=field_elements)
```

---

## Troubleshooting

### Issue: `ElementNode(tag='...') instead of <tag>...</tag>`

**Cause:** Rendering component without calling `render()` to HTML

**Solution:**
```python
from tvesa.core.renderer import render

# ❌ Wrong
content = f"{component()}"

# ✅ Correct
content = f"{render(component())}"
```

### Issue: `AttributeError: 'module' object has no attribute 'render_page'`

**Cause:** Importing module instead of function

**Solution:**
```python
# ❌ Wrong
from app.pages import dashboard

# ✅ Correct
from app.pages.dashboard import render_dashboard_page
```

### Issue: `AttributeError: 'function' object has no attribute 'render_page'`

**Cause:** Naming conflict between route handler and imported function

**Solution:**
```python
# ✅ Rename imports to avoid conflict
from app.pages.dashboard import render_dashboard_page

@app.get("/dashboard")
async def dashboard_page(request: Request):
    return render_dashboard_page(username=username)
```

### Issue: Syntax Error with Triple Quotes in f-strings

**Cause:** Triple quotes inside f-string literal

**Solution:**
```python
# ✅ Build HTML as variables first
html_content = '<div>Some HTML</div>'
card = render_dashboard_card(title="Card", content=html_content)

content = f"""
    {card}
"""
```

### Issue: Component Not Rendering with Props

**Cause:** Not calling component with `()`

**Solution:**
```python
# ❌ Wrong - Returns component object
component = MyComponent(prop="value")

# ✅ Correct - Calls render() and returns node tree
component = MyComponent(prop="value")
node_tree = component()  # This calls __call__()
```

---

## Quick Reference

### Import Patterns

```python
# Components
from app.components.base import BaseComponent
from tvesa.core.node import ElementNode, TextNode
from tvesa.core.renderer import render

# Pages
from app.pages.dashboard import render_dashboard_page
from app.pages.settings import render_settings_page

# Layouts
from app.layouts.dashboard_layout import dashboard_layout, render_dashboard_card
```

### Component Creation Template

```python
from app.components.base import BaseComponent
from tvesa.core.node import ElementNode, TextNode

class MyComponent(BaseComponent):
    """Description of component."""
    
    def render(self):
        # Get props
        prop1 = self.get_prop("prop1", "default")
        
        # Build classes
        classes = self.get_classes("base", "extra")
        
        # Return node tree
        return ElementNode(
            "div",
            attributes={"class": classes},
            children=[TextNode(prop1)]
        )
```

### Page Creation Template

```python
from app.layouts.dashboard_layout import dashboard_layout, render_dashboard_card

def render_page_name(username: str = "User") -> str:
    """Render page name page."""
    
    content = """
    <div class="page-content">
        <h1>Page Title</h1>
    </div>
    """
    
    return dashboard_layout(
        title="Page Name",
        content=content,
        username=username,
        current_page="page-id"
    )
```

### FastAPI Route Template

```python
@app.get("/page-route", response_class=HTMLResponse)
async def page_route(request: Request) -> str:
    """Render page."""
    user = getattr(request.state, "user", None)
    if not user:
        return JSONResponse(status_code=401, content={"detail": "Unauthorized"})
    
    username = user.get("username", "User")
    return render_page_name(username=username)
```

---

## Summary

Building Tvesa UI applications involves:

1. **Create Components** - Small, reusable Python classes
2. **Build Pages** - Combine components and content
3. **Wrap with Layouts** - Apply consistent chrome
4. **Render to HTML** - Use `render()` for conversion
5. **Serve with FastAPI** - Return from route handlers

Follow the patterns and best practices above to build scalable, maintainable UI applications.
