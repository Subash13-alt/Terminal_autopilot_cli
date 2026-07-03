from agents.planner_agent import create_plan
from agents.safety_agent import validate
from agents.command_agent import generate_commands
from agents.executor_agent import execute
from agents.verification_agent import verify
from agents.reflection_agent import reflect

def run_workflow(task):

    plan = create_plan(task)

    safe, risk = validate(plan)

    if not safe:
        return {
            "success": False,
            "risk": risk
        }

    command = generate_commands(task)

    result = execute(command)

    success = verify(result)

    analysis = reflect(result)

    return {
        "success": success,
        "plan": plan,
        "risk": risk,
        "command": command,
        "result": result,
        "analysis": analysis
    }