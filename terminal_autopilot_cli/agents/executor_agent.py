import os

def execute(command):

    print("\n====================")
    print("EXECUTOR CALLED")
    print("COMMAND RECEIVED:", command)
    print("====================\n")

    os.makedirs("workspace", exist_ok=True)

    # React Project
    if command == "CREATE_REACT_APP":

        project = "workspace/react_app"

        os.makedirs(project, exist_ok=True)
        os.makedirs(f"{project}/src", exist_ok=True)
        os.makedirs(f"{project}/public", exist_ok=True)

        with open(f"{project}/package.json", "w") as f:
            f.write("""
{
  "name": "react_app",
  "version": "1.0.0"
}
""")

        with open(f"{project}/src/App.js", "w") as f:
            f.write("""
function App() {
  return <h1>Hello React Application</h1>;
}

export default App;
""")

        print("REACT PROJECT CREATED")

        return {
            "success": True,
            "project": project
        }

    # Flask Project
    elif command == "CREATE_FLASK_APP":

        project = "workspace/flask_app"

        os.makedirs(project, exist_ok=True)

        with open(f"{project}/app.py", "w") as f:
            f.write("""
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello Flask"

if __name__ == "__main__":
    app.run(debug=True)
""")

        print("FLASK PROJECT CREATED")

        return {
            "success": True,
            "project": project
        }

    # FastAPI Project
    elif command == "CREATE_FASTAPI_APP":

        project = "workspace/fastapi_app"

        os.makedirs(project, exist_ok=True)

        with open(f"{project}/app.py", "w") as f:
            f.write("""
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello FastAPI"}
""")

        print("FASTAPI PROJECT CREATED")

        return {
            "success": True,
            "project": project
        }

    # Default Test File
    with open("workspace/test.txt", "w") as f:
        f.write("Executor Working Successfully")

    print("TEST FILE CREATED")

    return {
        "success": True,
        "project": "workspace"
    }