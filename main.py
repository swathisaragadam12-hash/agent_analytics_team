import os
from src.graph import app

def run_analytics_team(csv_file_path: str):
    print("🚀 Initializing Autonomous Multi-Agent Data Analytics Team...")
    
    # Ensure the output directories exist before running
    os.makedirs("output/charts", exist_ok=True)
    os.makedirs("output/reports", exist_ok=True)
    
    # Define the initial state inputs to kick off the graph
    initial_inputs = {
        "csv_path": csv_file_path,
        "generated_code": None,
        "execution_result": None,
        "final_report": None
    }
    
    # Run the compiled LangGraph workflow graph streamingly
    final_state = app.invoke(initial_inputs)
    
    print("\n🏁 Workflow execution complete!")
    
    # Save the beautifully generated report to the local output folder
    report_content = final_state.get("final_report", "No report generated.")
    report_path = "output/reports/executive_summary.md"
    
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report_content)
        
    print(f"📄 Success! Executive Markdown report saved to: {report_path}")
    print("📊 Check 'output/charts/' to see if the analyst plotted any visualizations.")

if __name__ == "__main__":
    # Test our team on the local dataset
    target_data = "data/sample_dataset.csv"
    run_analytics_team(target_data)