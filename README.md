# aws-kiro — Skills for Kiro Crew

This repository contains all skills installed via the [AWS Agent Toolkit](https://github.com/aws/agent-toolkit-for-aws) plus community skills for Python, MongoDB, and Git.

## Skills included

### AWS Toolkit (`skills/aws-toolkit/`)
Official AWS skills covering:
- **core/** — CDK, CloudFormation, Lambda, IAM, networking, security, Bedrock, observability, and more (28 skills)
- **specialized/** — analytics, databases (Aurora, DynamoDB, DocumentDB, RDS, Redshift…), EC2, media, migrations, marketplace, and more (110 skills)

### MongoDB (`skills/mongodb*/`)
Official MongoDB skills:
- `mongodb` — front-door routing skill (Atlas, deployments, CRUD)
- `mongodb-schema-design` — document modeling
- `mongodb-natural-language-querying` — plain-English → aggregation pipelines
- `mongodb-query-optimizer` — slow-query diagnosis and indexes
- `mongodb-search-and-ai` — vector search, RAG, full-text search
- `mongodb-connection` — driver connection pools and tuning
- `mongodb-atlas-stream-processing` — Kafka/S3/Lambda stream integration
- `mongodb-mcp-setup` — MCP server setup and credentials
- `mongodb-qe-size-estimation` — Queryable Encryption sizing

### Python (`skills/python*/`)
- `python` — PEP 8, type hints, async, Django, FastAPI, Flask patterns
- `python-testing` — pytest, fixtures, mocking, TDD
- `python-uv` — uv package manager workflows

### Git (`skills/git-workflow/`, `skills/gitflow/`)
- `git-workflow` — Conventional Commits, branch naming, PR process
- `gitflow` — Gitflow branching model

## Installation

Copy any skill directory to `~/.kiro/crew/skills/` and Kiro Crew picks it up automatically at the next session start.

```
# Example: install git-workflow globally
cp -r skills/git-workflow ~/.kiro/crew/skills/
```

Or add this repository path to **Settings → Skills → Extra skill paths** in the Kiro Crew dashboard.
