# AI-Powered Git Commit Message Generator

An intelligent CLI tool that analyzes staged git changes and generates conventional commit messages using LLM APIs.

## Installation

```bash
pip install -e .
```

For development:

```bash
pip install -e ".[dev]"
```

## Usage

```bash
# Generate commit message with default provider
ai-commit

# Specify LLM provider
ai-commit --provider openai
ai-commit --provider gemini
ai-commit --provider claude

# Auto-commit without confirmation
ai-commit --auto-commit

# Show help
ai-commit --help

# Show version
ai-commit --version
```

## Configuration

Set API keys via environment variables:

```bash
export OPENAI_API_KEY="your-key-here"
export GEMINI_API_KEY="your-key-here"
export ANTHROPIC_API_KEY="your-key-here"
```

## Development

Run tests:

```bash
pytest
```

Run with coverage:

```bash
pytest --cov=ai_commit_generator
```
