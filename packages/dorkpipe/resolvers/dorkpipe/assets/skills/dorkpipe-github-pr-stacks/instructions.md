# GitHub pull request stacks

## Inspect the chain

Read the repository's publishing guidance and identify the owner, repository, intended landing branch, open PR heads and bases, and current native GitHub stack membership. Inspect the published refs before editing titles or linking. Keep independent PRs separate. A GitHub stack is a linear chain of PRs in one repository; link cross-repository dependencies in the PR bodies.

For an existing non-native chain, verify each upper PR's base branch is the previous PR's head and that the head commits form a linear chain. A sibling targets the same parent on a different chain. Coordinate with its owner before moving shared layers or rewriting branches.

## Register and label

Link eligible PR URLs from the same repository bottom to top with `gh stack link --base <verified-landing-branch> <bottom-pr-url> <top-pr-url>`. Pass the verified landing branch explicitly so the CLI preserves the bottom PR's intended target. The [GitHub stacks API](https://docs.github.com/en/rest/pulls/stacks#create-a-pull-request-stack) also accepts the ordered PR numbers at `POST /repos/{owner}/{repo}/stacks`. Inspect existing stack membership before creating one. To extend an existing stack, use GitHub's [add pull requests endpoint](https://docs.github.com/en/rest/pulls/stacks#add-pull-requests-to-a-pull-request-stack) at `POST /repos/{owner}/{repo}/stacks/{stack_number}/add`. Supply only the new upper PR numbers, bottom to top. With `gh stack link`, pass the verified landing branch and the complete ordered chain so the CLI can identify the existing stack.

Read the stack back from GitHub and update the titles you own using the verified positions, total size, and landing branch. Use a prefix such as `[1/4 → dev]`, `[2/4 → dev]`, `[3/4 → dev]`, or `[4/4 → dev]`. A prefix may include the parent PR, such as `[2/4 on #18 → dev]`. Keep the original descriptive title after the prefix. Coordinate title updates for shared layers when the stack size or order changes.

Use GitHub's stack page in the handoff. Record the immediate parent and the final landing branch for each layer, including the actual landing branch of any already-merged layer. If a sibling or unsupported chain remains outside the native stack, give its actual parent and leave ordinal labels for verified stack members.

## Follow review

After updating stack membership or titles, recheck the exact heads, required checks, and unresolved review threads. Leaving a stack open for review keeps approval, merge, queueing, and auto-merge under the user's control. GitHub can land a contiguous ready stack together when the user chooses to merge an upper layer.

Repositories can call DorkPipe's advisory `github-pr-stack-title.yml` workflow on PR events. It reads GitHub's current stack metadata, checks the titles of all open layers, and reports warnings. Stack membership changes may precede the next PR event. After changing a stack, read it back and update each affected title; the title edits trigger the advisory.
