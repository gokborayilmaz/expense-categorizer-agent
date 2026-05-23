import os
import sys
from dotenv import load_dotenv

from agents.categorizer_agent import ExpenseCategorizerAgent

def main():
    load_dotenv()

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("❌ Error: OPENAI_API_KEY not found in environment.")
        print("   Copy .env.example to .env and add your key.")
        sys.exit(1)

    print("📊 Categorizing your expenses...\n")

    csv_path = "sample.csv"
    if not os.path.exists(csv_path):
        print(f"❌ Error: {csv_path} not found.")
        print("Please create sample.csv in the root folder with some transaction data.")
        sys.exit(1)

    with open(csv_path, "r", encoding="utf-8") as file:
        csv_content = file.read()

    categorizer = ExpenseCategorizerAgent()
    result = categorizer.categorize_csv(csv_content)

    print("\n✅ CATEGORIZED EXPENSES:")
    print("-" * 60)
    for expense in result.expenses:
        print(f" 📅 {expense.date:<12} | 🛒 {expense.category:<15} | 💲 {expense.amount:<8} | 📝 {expense.description}")

    print("-" * 60)
    
    print(f"\n📊 CATEGORY TOTALS:")
    for ct in result.category_totals:
        print(f"  {ct.category:<18}: 💲 {ct.total_amount:.2f}")

    print(f"\n💡 SUMMARY:")
    print(f"  {result.summary}")
    print(f"\n{'=' * 60}\n")

if __name__ == "__main__":
    main()
