# HTML tags DSL

def div(*children, **attributes):
    return create_element("div", *children, **attributes)

def span(*children, **attributes):
    return create_element("span", *children, **attributes)

def p(*children, **attributes):
    return create_element("p", *children, **attributes)

def h1(*children, **attributes):
    return create_element("h1", *children, **attributes)

def h2(*children, **attributes):
    return create_element("h2", *children, **attributes)

def h3(*children, **attributes):
    return create_element("h3", *children, **attributes)

def h4(*children, **attributes):
    return create_element("h4", *children, **attributes)

def h5(*children, **attributes):
    return create_element("h5", *children, **attributes)

def h6(*children, **attributes):
    return create_element("h6", *children, **attributes)

def button(*children, **attributes):
    return create_element("button", *children, **attributes)

def input(**attributes):
    return create_element("input", **attributes)

def form(*children, **attributes):
    return create_element("form", *children, **attributes)

def label(*children, **attributes):
    return create_element("label", *children, **attributes)

def a(*children, **attributes):
    return create_element("a", *children, **attributes)

def img(**attributes):
    return create_element("img", **attributes)

def ul(*children, **attributes):
    return create_element("ul", *children, **attributes)

def ol(*children, **attributes):
    return create_element("ol", *children, **attributes)

def li(*children, **attributes):
    return create_element("li", *children, **attributes)

def table(*children, **attributes):
    return create_element("table", *children, **attributes)

def tr(*children, **attributes):
    return create_element("tr", *children, **attributes)

def td(*children, **attributes):
    return create_element("td", *children, **attributes)

def th(*children, **attributes):
    return create_element("th", *children, **attributes)

def create_element(tag, *children, **attributes):
    """
    Helper function to create an HTML element node.
    """
    return {
        "tag": tag,
        "children": children,
        "attributes": attributes,
    }
