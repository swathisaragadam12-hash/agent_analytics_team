from typing import TypedDict, List, Optional

class AnalystState(TypedDict):
    # 1. The path to the CSV dataset we want to analyze
    csv_path: str
    
    # 2. The Python code that the Data Analyst Agent decides to write
    generated_code: Optional[str]
    
    # 3. The response from running that code (either data console output or an error traceback)
    execution_result: Optional[str]
    
    # 4. The final beautifully formatted Markdown report written for the user
    final_report: Optional[str]