# Auto PR Review Agent 🤖💻

A LangGraph-based agent that automatically reviews GitHub Pull Requests. 

## Problem It Solves
Reviewing large pull requests is time-consuming. Often, small bugs or stylistic issues slip through. I built this agent to act as a "first pass" reviewer. 

## Features
- Fetches git diffs directly using the GitHub API (`PyGithub`).
- Uses **LangGraph** to orchestrate the review process (Read Diff -> Analyze Security -> Analyze Logic -> Summarize).
- Posts a Markdown formatted comment back to the PR (requires proper GH tokens).

## Architecture
I chose LangGraph over standard LangChain chains because PR review requires cyclic reasoning. Sometimes the agent needs to look at a file, realize it's missing context, and fetch a related file before finalizing the review.

## Setup
1. Define `GITHUB_TOKEN` and `GOOGLE_API_KEY` in `.env`.
2. Run `python cli.py --repo "owner/repo" --pr 123`
