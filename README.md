<div align="center">

<img src="plugin/assets/kino.svg" width="112" alt="Kino Pro Community icon">

# Kino Pro Community Edition

**A lightweight open-source directing workflow for video prompts and shot plans.**

[Русский README](README.ru.md) · [Examples](examples/README.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

</div>

Kino Pro Community helps creators describe a scene clearly before opening a video generator. It turns a messy spoken idea into a prompt, makes shot timing explicit, preserves named references and continuity, or revises one concrete issue without replacing the whole creative brief.

## What is included

- A compact provider-neutral skill, in English with Russian-language support.
- Planning for single-take or multi-shot scenes, reference assignments and animation blocking.
- A focused revision and continuity checklist.
- A small local JSON shot-plan validator for deterministic runtime, reference and continuity checks.

The Community Edition is a deliberately small, independent package. It does not contain the full private production knowledge base, model-specific prompt libraries or client work.

### Quick start

If the approved public plugin becomes available, find **Kino Pro Community** in the ChatGPT or Codex plugin directory and install it. Until then, this repository is the source candidate. In a skill-capable host, load `plugin/skills/kino-pro-community/SKILL.md` together with its adjacent references. Alternatively, add this repository's local marketplace from the Codex CLI (after cloning and inspecting the files):

```sh
codex plugin marketplace add ./kino-pro-community
```

Open the Plugins directory, choose the community marketplace and install the listed plugin if your client supports local sources. The public listing has not yet been approved; local install behavior still needs end-to-end testing in both clients. See the [official packaging documentation](https://developers.openai.com/plugins/build/plugins) for host-specific setup.

Try:

> Kino Pro Community: convert my idea into an 8-second continuous shot. A courier drops a bronze key in a puddle, spots its reflection, and retrieves it. No cuts, no dialogue.

The result is a text prompt, not rendered footage. Use an authorized video-generation service separately. Confirm its current capabilities, credit cost, reference syntax, and supported input/output settings before generating. No accounts, API keys, telemetry, automatic generations or paid services are required by this package.

### Optional offline validator

Python 3.10+; standard library only. It accepts a small JSON shot plan, checks timing and reference labels, and reports clear errors. It cannot judge acting, rendered physical realism, or artistic merit.

```sh
python tools/validate_plan.py examples/bronze-key.json
python -m unittest discover -s tests -v
python tools/build_plugin.py
```

## Feedback

Try a real scene and tell us what worked or broke: the [feedback template](.github/ISSUE_TEMPLATE/feedback.yml) asks for the brief, expected result, observed result and version. Do not attach confidential/client assets, credentials, or content you do not have permission to share. Honest criticism and unsuccessful examples help improve the project. Outside feedback and adoption are not assumed and will be reported only when real.

## Status

Version 0.1.0 is a community preview. The bundled examples are synthetic and the validator and package structure are tested locally. No claim is made about end-to-end installation, generation success, directory acceptance or user adoption. Independent project, not affiliated with OpenAI or any video model provider.

MIT licensed for the original public files in this repository only. See [LICENSE](LICENSE).
