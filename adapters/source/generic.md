# Generic source discovery

Bind `source.read` to the host's supported source provider or authorized local checkout. Accept explicit organization, project, repository, or directory boundaries. Do not treat all connected organizations as authorized scope.

Enumerate metadata with a provider-appropriate cursor and preserve coverage. Then read relevant project instructions, source layout, manifests, build/test declarations, API contracts, CI, deployment definitions, and documentation. Detect existing local conventions rather than creating a preferred application structure.

Record source revision and evidence for each repository/context claim. Private hostnames and remote URLs stay in the private workspace. Read scripts as data during discovery; executing a checkout requires a separately authorized isolated execution environment.

Return the generic observation contract regardless of provider. Missing permissions, unsupported APIs, absent deployment links, and ambiguous ownership remain explicit gaps. The adapter should be able to support a local repository without pretending that it queried a remote organization's full inventory.
