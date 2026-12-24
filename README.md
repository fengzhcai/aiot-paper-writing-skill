# AIoT Paper Writing Skill

Draft, structure, polish, de-AI, and audit English academic papers in the AIoT domain (embedded and IoT systems, edge intelligence, wireless communication, and real-world deployments), especially for IEEE journals and conferences.

## Layout

```text
.agents/skills/aiot-paper-writing/
├── SKILL.md
├── references/
│   ├── style-examples.md
│   └── deai-polish-guide.md
└── scripts/
    └── check_polish.py
```

Place this folder inside a project so the agent can load the skill when writing, outlining, polishing, de-AI editing, reviewing, or extending an AIoT paper.

## Use

Copy `.agents/skills/aiot-paper-writing` into the project:

```text
your-project/
└── .agents/
    └── skills/
        └── aiot-paper-writing/
            ├── SKILL.md
            ├── references/
            │   ├── style-examples.md
            │   └── deai-polish-guide.md
            └── scripts/
                └── check_polish.py
```

The skill applies when drafting a full manuscript, refining or de-AI editing an existing section (Abstract, Introduction, Related Work, System Architecture, Methodology, Evaluation, or Conclusion), or preparing a conference-to-journal extension.

### Optional Local Check Script

Requires Python 3.9+ (standard library only):

```bash
python .agents/skills/aiot-paper-writing/scripts/check_polish.py scan draft.tex
python .agents/skills/aiot-paper-writing/scripts/check_polish.py diffcheck before.tex after.tex
```
