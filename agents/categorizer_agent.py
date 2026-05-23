from upsonic import Agent, Task
from config.constants import MODEL_NAME
from models.expense import CategorizedExpenses

class ExpenseCategorizerAgent:
    def __init__(self, model: str = MODEL_NAME):
        self.agent = Agent(
            name="Expense Categorizer",
            role="Financial data processor",
            model=model,
            goal="Analyze raw CSV transaction data and categorize expenses accurately.",
            instructions="You are an expert at classifying bank and credit card transactions. Read the provided CSV data and group each row into a logical category like Groceries, Dining, Transport, Utilities, Entertainment, or Other. Be precise and clean."
        )

    def categorize_csv(self, csv_content: str) -> CategorizedExpenses:
        task = Task(
            f"Categorize the following CSV transactions:\n\n{csv_content}",
            response_format=CategorizedExpenses
        )
        self.agent.do(task)
        return task.response
