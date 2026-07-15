from app.agents.graph import build_graph


class CRMAgent:

    def __init__(self):
        self.graph = build_graph()

    def run(self, user_input: str):
        result = self.graph.invoke(
            {
                "user_input": user_input,
                "response": ""
            }
        )

        return result["response"]


crm_agent = CRMAgent()