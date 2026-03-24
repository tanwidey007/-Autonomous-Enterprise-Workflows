import re
import uuid
from datetime import datetime
import random


transcript = """
Rahul: We need to finish the UI design by Friday.
Priya: I will handle backend API integration.
Amit: Someone should prepare the presentation.
Rahul: Fix the login bug urgently.
"""

participants = ["Rahul", "Priya", "Amit"]


class AuditAgent:
    def __init__(self):
        self.logs = []

    def log(self, step, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.logs.append(f"[{timestamp}] [{step}] {message}")

    def show(self):
        print("\n=== AUDIT TRAIL ===")
        for log in self.logs:
            print(log)



class ParserAgent:
    def extract(self, transcript):
        actions = []
        lines = transcript.strip().split("\n")

        for line in lines:
            speaker, text = line.split(":", 1)

            if any(k in text.lower() for k in ["need", "should", "fix", "handle"]):
                actions.append({
                    "id": str(uuid.uuid4()),
                    "task": text.strip(),
                    "speaker": speaker.strip()
                })

        return actions



class AssignmentAgent:
    def assign(self, actions):
        for action in actions:
            if "someone" in action["task"].lower():
                action["owner"] = None
            else:
                action["owner"] = action["speaker"]
        return actions



class ValidationAgent:
    def validate(self, actions):
        for action in actions:
            if action["owner"] is None:
                action["status"] = "NEEDS_CLARIFICATION"
            else:
                action["status"] = "VALID"
        return actions



class ErrorHandlerAgent:
    def resolve(self, actions, participants):
        for action in actions:
            if action["status"] == "NEEDS_CLARIFICATION":
                # Simulate asking clarification → assign randomly
                action["owner"] = random.choice(participants)
                action["status"] = "AUTO_ASSIGNED_AFTER_ESCALATION"
        return actions



class TaskAgent:
    def create(self, actions):
        tasks = []
        for action in actions:
            tasks.append({
                "task_id": action["id"],
                "description": action["task"],
                "owner": action["owner"],
                "status": action["status"],
                "created_at": datetime.now().strftime("%Y-%m-%d")
            })
        return tasks



class Orchestrator:
    def __init__(self):
        self.audit = AuditAgent()
        self.parser = ParserAgent()
        self.assignment = AssignmentAgent()
        self.validator = ValidationAgent()
        self.error_handler = ErrorHandlerAgent()
        self.task_agent = TaskAgent()

    def run(self, transcript, participants):
        self.audit.log("START", "Workflow started")

        actions = self.parser.extract(transcript)
        self.audit.log("PARSE", f"{len(actions)} actions extracted")

        actions = self.assignment.assign(actions)
        self.audit.log("ASSIGN", "Owners assigned")

        actions = self.validator.validate(actions)
        self.audit.log("VALIDATE", "Validation completed")

        # Handle ambiguity / failure
        if any(a["status"] == "NEEDS_CLARIFICATION" for a in actions):
            self.audit.log("ERROR", "Ambiguity detected → resolving")
            actions = self.error_handler.resolve(actions, participants)

        tasks = self.task_agent.create(actions)
        self.audit.log("TASK", "Tasks created")

        self.audit.log("END", "Workflow completed")

        return tasks



if __name__ == "__main__":
    system = Orchestrator()
    tasks = system.run(transcript, participants)

    print("\n=== FINAL TASKS ===")
    for t in tasks:
        print(t)

    system.audit.show()