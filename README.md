# RainforestQA Plugin

Claude Code plugin for working with RainforestQA testing service and the `rainforest` CLI tool.

## Features

- CLI command reference and assistance
- Test run management
- CI/CD integration guidance

## Installation

```bash
# Add marketplace (if not already added)
/plugin marketplace add emeraldsci-modern/ecl-claude-plugins

# Install plugin
/plugin install rainforest@ecl-claude-plugins
```

## Usage

The plugin auto-invokes when working with RainforestQA topics. You can also invoke directly:

```
/rainforest run tests with tag "smoke"
/rainforest check status of run 12345
/rainforest help with CI integration
```

## Skills

| Skill | Description |
|-------|-------------|
| `rainforest` | Main reference for CLI commands and testing workflows |
