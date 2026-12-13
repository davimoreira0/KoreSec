# Contributing to KoreSec

Thanks for considering a contribution. This guide explains how to propose changes to the project.

## Before you start

- Read the [Code of Conduct](CODE_OF_CONDUCT.md) and follow it in project discussions.
- For security vulnerabilities, follow the private reporting process in [SECURITY.md](SECURITY.md) instead of opening a public issue.
- Open an issue first for large changes so the approach can be discussed before you spend time implementing it.
- Only test security tools against systems you own or are explicitly authorized to assess.

## Making a change

1. Fork the repository and create a focused branch from the default branch.
2. Keep changes consistent with the existing Python style and module structure.
3. Validate your change locally. Include the steps you used and their results in the pull request.
4. Update the README or other documentation when behavior, options, dependencies, or setup instructions change.
5. Keep each pull request focused, and explain its purpose, relevant changes, and any limitations.

## Pull requests

Before submitting a pull request, check that:

- The change addresses one clear issue or improvement.
- User input and external command arguments are handled safely.
- New dependencies and system requirements are documented.
- No credentials, private data, or unrelated generated files are included.
- The description explains how the change was checked.

Open the pull request against the default branch. A maintainer may ask for changes or clarification before merging.

## Issues and feature requests

When opening an issue, provide enough detail to reproduce the problem, such as the operating system, Python version, command or menu option used, and relevant error output. Remove secrets and personal data before posting logs.

For feature requests, describe the problem the feature would solve and how you expect it to work. Security related reports should be submitted according to [SECURITY.md](SECURITY.md), not as public issues.

## Development notes

KoreSec is under active development, and some menu categories are not implemented yet. Contributions that improve existing features, input validation, documentation, accessibility, or defensive use are welcome. See the [README](README.md) for setup instructions and the current project overview.
