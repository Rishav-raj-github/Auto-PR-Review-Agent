import argparse
from src.agent import run_agent

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the Auto PR Review Agent.")
    parser.add_argument("--repo", type=str, required=True, help="GitHub repo (e.g. facebook/react)")
    parser.add_argument("--pr", type=int, required=True, help="Pull Request number")
    
    args = parser.parse_args()
    
    print(f"Starting review for {args.repo}#{args.pr}...")
    review_comment = run_agent(args.repo, args.pr)
    
    print("\n" + "="*40 + "\nFinal Output:\n" + "="*40)
    print(review_comment)
