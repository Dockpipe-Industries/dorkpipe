# Pull and merge request stacks

## Verify the chain

Read the repository's publication guidance. Identify the hosting provider and edition, repository, intended landing branch, each open request's source and immediate target, exact head, and any recorded stack membership. Use provider readback and published Git refs; titles are for communication.

In a linear stack, the bottom request targets the landing branch and each upper request targets the source branch directly below it. Verify commit ancestry as well as branch names. Two requests with the same parent are siblings. Keep independent work separate and link dependencies that cross repositories. Before calling a sibling superseded, verify that its commits or full changes are present in the replacement and link its review evidence.

## Label and explain the landing order

Keep verification requests read-only. Create or extend provider stack membership only when authorized, and use the host's stack feature when it supports the verified chain. Otherwise describe it as a branch chain and link the adjacent requests. Number verified layers from the bottom, using titles such as `[2/4 → dev] Review the wire replay`. A title may also name the parent, for example `[2/4 on #18 → dev]` on GitHub or `[2/4 on !18 → dev]` on GitLab. Show a sibling's immediate target in its title and keep ordinal positions for the verified chain.

In the handoff, state the immediate target, final landing branch, and what merging a given request today actually lands. Include the native stack page when available. Recheck metadata, exact heads, current diffs, required checks, and unresolved review threads after an edit, a retarget, or a lower-layer merge. Refresh the numbering when the chain changes. Coordinate changes to shared layers with their owners. Leave approval, merge, queueing, and auto-merge to the user unless expressly authorized.

## GitHub

Read native membership from the pull request and [Stacks API](https://docs.github.com/en/rest/pulls/stacks). For a new stack of eligible PRs in one repository, pass the verified landing branch explicitly to `gh stack link --base <landing-branch> <bottom-pr-url> <top-pr-url>`; list every layer in order. To extend an existing stack, supply only the new upper PR numbers to `POST /repos/{owner}/{repo}/stacks/{stack_number}/add`. Read membership and order back before numbering titles. GitHub can land a contiguous native stack through the selected upper layer when its merge requirements pass. For a branch chain outside native stacks, use the verified immediate base to explain the merge result.

The optional `check-pr-stack-title.yml` caller runs on supported PR events and calls the reusable `github-pr-stack-title.yml` workflow. After changing stack membership, verify the current stack and its titles. After removing a PR, verify the remaining members directly or run the advisory manually using a remaining open member. Check the run for the notice confirming it checked open PR titles in the intended stack, then address any title warnings. If the notice is absent, verify titles directly or retry with a confirmed open member of the stack. A `stacked` event or title edit can start the advisory, which checks all open layers of a verified stack. GitHub skips `pull_request` workflows for PRs with merge conflicts and suppresses `edited` runs when a workflow uses its `GITHUB_TOKEN` to edit a title. If no advisory runs, verify the titles directly or run **Check PR stack title** from Actions with any open member’s PR number once the caller is on the default branch.

## GitLab

Read the [merge request API](https://docs.gitlab.com/api/merge_requests/#get-single-merge-request) for the source and target projects and branches. Keep the `!number` MR links and the final branch in the handoff. When the installed CLI and repository workflow support the experimental [GitLab stacked-diffs workflow](https://docs.gitlab.com/user/project/merge_requests/stacked_diffs/), use it only within the authorized publication and history-rewrite scope. Inspect every target again after a lower MR merges. For ordinary chained MRs, verify and retarget the next MR if needed, then recheck its diff and pipeline. An MR's current target determines where it lands.

## Bitbucket

For Cloud, read the source and destination repositories and branches through the [Bitbucket pull request API](https://developer.atlassian.com/cloud/bitbucket/rest/api-group-pullrequests/). For Data Center, use its [pull request API](https://developer.atlassian.com/server/bitbucket/rest/v900/api-group-pull-requests/) and inspect `fromRef` and `toRef`. Describe an ordinary chain using the live destination of each PR. After a lower layer lands, check the next PR's destination, current diff, and merge checks before proceeding.

## Azure DevOps

On Azure Repos, use [the PR overview or `az repos pr show --id`](https://learn.microsoft.com/en-us/azure/devops/repos/git/view-pull-requests#open-a-pull-request) and inspect `sourceRefName` and `targetRefName`. Set an explicit target when opening each authorized layer, since Azure Repos can suggest one from branch history. After a lower layer lands, read back the next PR's target. When a retarget is needed and authorized, use [Change target branch](https://learn.microsoft.com/en-us/azure/devops/repos/git/pull-requests#change-the-target-branch-of-an-active-pull-request), then verify the preview merge and branch policies.
