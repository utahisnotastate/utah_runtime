# Security Policy

## Supported versions

Security fixes are applied to the default branch of [utah_runtime](https://github.com/utahisnotastate/utah_runtime).

## Reporting a vulnerability

Please **do not** open a public issue for sensitive security problems.

Open a private [GitHub Security Advisory](https://github.com/utahisnotastate/utah_runtime/security/advisories/new) or contact the repository owner through GitHub.

## Operational notes

- Never commit `UTAH_API_KEY` or vendor secrets; use environment variables.
- The CLI runs Node.js with the privileges of the invoking user—use containers and least privilege in production.
- Lazarus may rewrite source files on disk when using the file-based orchestrator; review patches in CI before deploying.
