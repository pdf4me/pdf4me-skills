# PDF4me Agent Skills

Agent skills for developers using AI agents with PDF4me. This repo currently includes the `pdf4me-api` skill, which helps an agent work with PDF, Word, Excel, and image processing tasks through the PDF4me REST API.

## Installation

```bash
npx skills add https://github.com/pdf4me/pdf4me-skills.git --skill pdf4me-api
```

## Usage

Once installed, the skill is automatically available to the agents you chose during installation. Do note: sometimes agents also require you to activate the skill after installation.

## Prerequisites

- A PDF4me API key from `https://dev.pdf4me.com/dashboard/#/api-keys/`
- Access to the PDF4me REST API at `https://api.pdf4me.com`

## Skill Structure

The skill follows the Agent Skills format:

- `skills/pdf4me-api/SKILL.md` - Skill manifest, routing, and usage guidance
- `skills/pdf4me-api/references/` - API reference notes grouped by feature area
- `skills/pdf4me-api/examples/` - Small example scripts for common flows
