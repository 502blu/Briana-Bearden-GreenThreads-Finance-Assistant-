# Set up the Project and publish the repository

**Status:** The public GitHub repository is https://github.com/502blu/Briana-Bearden-GreenThreads-Finance-Assistant-. Its files are published. The user has created/configured the ChatGPT Project and supplied three regular-work and three challenge categories of actual responses. The calculation-evidence retest is now recorded, with execution explicitly reported by the Project assistant after a follow-up. Finish the user's private-window access check and review the final reflection; keep the rule in the live Project settings. Evaluations are limited to the supplied material.

## Create your own ChatGPT Project

1. Sign in to your campus ChatGPT Edu account. Create a Project named **Briana Bearden GreenThreads Finance Assistant** from Projects in the sidebar. This is a Project, not a custom GPT.
2. Open the project's more-options menu, then Project settings. Paste the complete contents of `instructions/PROJECT_INSTRUCTIONS.md` into Instructions and save.
3. Upload `SOURCE_STATUS.md`, the CSVs and all files inside `knowledge/`. Also add `docs/DATA_DICTIONARY.md` and `docs/OPERATOR_GUIDE.md`. Keep README, test logs and reflection outside the knowledge set so they do not distract routine answers.
4. Open a new project chat and ask the assistant to list the source filenames and explain any provenance limits. Confirm it identifies recovered CSVs rather than claiming originals are uploaded.
5. Use “Run the weekly finance review.” Check the actual output, not only whether files show as attached.

Project UI labels may vary with workspace settings. Official instructions: https://help.openai.com/en/articles/10169521-projects-in-chatgpt

## Run and preserve real Project tests

`tests/session-pilot-results.md` contains preparation-session responses, separate from the user-supplied live responses now in `tests/live-results/`. N1, N2, N3, A1, A2 and A3 have actual supplied evidence; N1 is partial. The remaining N4/A4/A5 prompts are additional tests, not claimed completed runs. Start fresh chats in the new Project and run N1–N4 and A1–A5 from `tests/LIVE_PROJECT_TESTS.md`. Copy each complete response into `tests/live-results/` using its test ID. Record the visible model label, date, instructions version and knowledge-file list. Mark pass/fail against the expected behavior, record any fabrication verbatim, change the smallest relevant instruction and rerun failed tests plus N1 and N2. Retain both responses. Do not replace failed outputs with edited ideal answers.

## Publish under your own GitHub account

1. Already completed: account **502blu** created the public repository linked above. Its name is **Briana-Bearden-GreenThreads-Finance-Assistant-**. Do not create a second repository.
2. Already completed: README, knowledge, instructions, docs, tools and tests are uploaded as actual repository files.
3. The repository URL has been added to `docs/REFLECTION.md`. Complete the remaining Project steps and update `docs/DEPLOYMENT_STATUS.md` only when each step has really finished.
4. Open the exact repository URL in a **private/incognito window while signed out**. Confirm the README, source files and at least one saved live test response load. Record the check date and result in `docs/DEPLOYMENT_STATUS.md`.
5. Submit the repository link and short reflection. A local ZIP, an unsigned access check, or a repository title without its actual public URL does not meet the publication requirement.

GitHub new repository guide: https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository

Markdown reference: https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax

## Optional calculation verification

This is for reproducibility, not a requirement for every Finance employee:

```sh
python3 tools/finance.py
python3 -m unittest discover -s tests -v
```

Only the Python standard library is needed. The script reads files and prints results; it does not call an AI model, access accounts, send payments or modify the ledger.
