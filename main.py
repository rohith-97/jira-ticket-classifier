import os
import argparse
from src.jira_client import JiraClient
from src.ai_classifier import AIClassifier
from src.data_processor import DataProcessor
from config.config import DEFAULT_JQL, MAX_ISSUES

def main():
    parser = argparse.ArgumentParser(description='JIRA Ticket AI Classifier')
    parser.add_argument('--jql', type=str, default=DEFAULT_JQL, help='JQL query to fetch tickets')
    parser.add_argument('--max-issues', type=int, default=MAX_ISSUES, help='Maximum issues to process')
    parser.add_argument('--model', type=str, default='gpt-3.5-turbo', help='AI model to use')
    parser.add_argument('--output', type=str, default='classification_results', help='Output filename')
    
    args = parser.parse_args()
    
    print("🚀 Starting JIRA AI Classifier")
    print(f"📋 JQL: {args.jql}")
    print(f"🤖 Model: {args.model}")
    print(f"📊 Max Issues: {args.max_issues}")
    print("=" * 50)
    
    # Initialize components
    jira_client = JiraClient()
    classifier = AIClassifier(model=args.model)
    processor = DataProcessor()
    
    try:
        # Step 1: Fetch tickets from JIRA
        print("📥 Fetching tickets from JIRA...")
        tickets = jira_client.get_issues(args.jql, args.max_issues)
        
        if not tickets:
            print("❌ No tickets found!")
            return
        
        print(f"✅ Retrieved {len(tickets)} tickets")
        
        # Step 2: Classify tickets
        print("🎯 Classifying tickets with AI...")
        classified_tickets = classifier.batch_classify(tickets)
        
        # Step 3: Process results
        print("💾 Saving results...")
        df = processor.save_results(classified_tickets, f"{args.output}.csv")
        
        # Step 4: Generate report
        print("📈 Generating report...")
        report = processor.generate_report(df)
        
        # Step 5: Export training data
        print("📚 Exporting training data...")
        training_data = processor.export_for_training(df)
        
        # Final summary
        print("\n" + "=" * 50)
        print("✅ Classification Complete!")
        print(f"📊 Total tickets processed: {report['summary']['total_tickets']}")
        print(f"🎯 Categories found: {report['summary']['categories_distribution']}")
        print(f"💪 Average confidence: {report['summary']['average_confidence']:.2f}")
        print(f"💾 Results saved to: outputs/{args.output}.csv")
        print(f"📄 Report saved to: outputs/classification_report.json")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        raise

if __name__ == "__main__":
    main()