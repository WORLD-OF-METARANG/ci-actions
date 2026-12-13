# Gemini spec checks on fork pull requests

## Problem

The required Gemini check runs through the consumer's pull_request workflow. GitHub withholds GEMINI_API_KEY on fork pull requests, so the check fails before it evaluates the diff. This blocks shop-3d-api PR #45 even though its governance check passes.

## Proposed workflow

1. Provision a separate base-branch workflow in consumer repositories, triggered by pull_request_target for opened, reopened, synchronize, and edited events targeting protected branches.
2. Keep the privileged workflow limited to trusted base-repository workflow code and pinned actions. Fetch the pull request metadata and file patches through the GitHub API. Never check out a pull request ref, execute contributor code, or consume artifacts from untrusted runs. Keep ordinary CI and security scans on pull_request.
3. Give the evaluator only the permissions needed to read the pull request and linked issue. Pass the Gemini secret only to the evaluator step. Treat the title, description, issue body, and patch as data. Validate the response schema before making a decision.
4. Publish one dedicated required status on the evaluated pull request head SHA from a separate publishing job with statuses: write. Set it pending at the start of each evaluation. Re-fetch the pull request before publishing a final verdict and discard stale runs for a changed head. Publish a failure for missing configuration or evaluator errors.
5. Roll out the base workflow and require the new status on a pilot repository before removing the existing Gemini check requirement. Continue to require governance independently. Apply the same status on same-repository and fork pull requests so every PR targeting a protected branch has a single required verdict.

## Acceptance checks

- A fork PR and a same-repository PR each receive a verdict for the exact evaluated head SHA.
- A push while evaluation is running cannot carry an earlier success to the new SHA.
- A missing secret or invalid model response fails the required status.
- A contributor changing workflows or adding executable files cannot execute them in the trusted run.
- A passing status is attributable only to the trusted publisher.

Pilot failure: https://github.com/WORLD-OF-METARANG/shop-3d-api/actions/runs/49068128595/job/150935190422
