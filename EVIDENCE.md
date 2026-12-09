# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: [bd65098bbb8075c626b18ed2aa5da12e66fe88c0]
- Reused lab files, tests and examples: [calculator.py, ci.yml]
- Feature branch and PR: [https://github.com/Jevans1111/calculator/tree/coursework]
- Self-review: [checked that i was merging coursework files only to the coursework branch ]

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: [R 1, test_batch_calculator ]
- Expected result and actual failure: [not implemented error ]
- Before/fix commits: [a6de50c, c0b14e1]
- Failing/passing local runs: [commands, outcomes and evidence/local-before.txt, /local-after.txt]
- Failing/passing CI runs: [[URLs](https://github.com/Jevans1111/calculator/actions/runs/47678437327/job/146173586679), matching commit hashes and saved files in evidence/ci-before.png, ci-after.png]
- CI diagnosis: [event, runner, job, failed step and useful log message]
- Cause and implementation fix: [explain what changed and why]

## 3. Repeatable checks and local hook

- Common check script: [check-script.sh ran localy,]
- Prerequisites and hook installation: [ enable hook by putting it in .git folder]
- Blocked commit attempt: [[coursework bbcc818] pre commit, FAILED test_batch_calculator.py::test_addition - AssertionError: assert ('OK', 10.0, '') == ('OK', 552, ''), base commit and working-tree state]
- Permitted commit after the fix: [noneshown as commit is reset to default [coursework bbcc818] ]
- Hook limitations and independent CI checks: [hook can be bypassed by temporarily disabling it]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [/evidence/run-commands-used.txt  /evidence/result.csv, /mixed-result.csv]
- Container build/run commands and image tag: [podman build -t calculator:1.0.0 .  , see run-commands-used.txt, image tag calculator:1.0.0]
- Input/output transfer: [folders mounted to docker in the run command]
- Mixed-run interpretation: [process continued after error inputs]
- Python version and Docker environment: [python 3.12.3, podman version 4.9.3, on scc scalfell]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
