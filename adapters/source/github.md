# GitHub source discovery

Use this adapter only for a GitHub scope explicitly supplied by the operator. The core remains provider-neutral.

1. Confirm the connected identity and authorized organization or exact repository scope. Repository access can be partial even when the organization is visible.
2. List repositories through an available connector, API, or authenticated CLI. Follow pagination to completion; a first page is not a complete organization inventory. Record forks, archived repositories, exclusions, and permission gaps.
3. Record canonical repository identity, default branch, revision, visibility, language/build indicators, and relevant metadata. Avoid reading every file before selecting relevant surfaces.
4. Inspect existing instructions, README/docs, manifests, lockfiles, CI, API specifications, tests, container/deployment definitions, and IaC. Discover actual commands from these sources without running repository hooks.
5. Correlate deployment/image/version metadata with infrastructure evidence. Name similarity is only an inference. Preserve exact source revision and file location in evidence.

The REST organization-repository endpoint is `GET /orgs/{org}/repos`; available results depend on access. Its pagination must be followed using the documented mechanism. A connector that cannot return all pages must report partial coverage rather than infer the remainder.

References: [repository API](https://docs.github.com/en/rest/repos/repos#list-organization-repositories), [pagination](https://docs.github.com/en/rest/using-the-rest-api/using-pagination-in-the-rest-api).
