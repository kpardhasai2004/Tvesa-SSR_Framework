import argparse
import os

def create_project(project_name):
    """Scaffold a new Tvesa project."""
    os.makedirs(f"{project_name}/components", exist_ok=True)
    os.makedirs(f"{project_name}/pages", exist_ok=True)
    os.makedirs(f"{project_name}/static", exist_ok=True)

    with open(f"{project_name}/app.py", "w") as f:
        f.write("""
from tvesa import component

@component
def App():
    return "<h1>Hello, Tvesa!</h1>"

if __name__ == "__main__":
    print("Run your Tvesa app here!")
""")

    print(f"Project '{project_name}' created successfully!")

def main():
    parser = argparse.ArgumentParser(description="Tvesa CLI Tool")
    parser.add_argument("new", help="Create a new Tvesa project")
    args = parser.parse_args()

    if args.new:
        create_project(args.new)

if __name__ == "__main__":
    main()
