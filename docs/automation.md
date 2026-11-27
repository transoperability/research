# Catalogue and distribution integration

The approved research register is the single source for generating the catalogue, website research cards and communication drafts. Do not read a live internal research workspace directly into a public repository.

Proposed flow: approved release manifest → validate fields and local/external evidence pointers → render catalogue → stage a reviewed Git diff → owner-authorized release → verify public readback → prepare website and social updates.

Validation should detect duplicate IDs, dangling claim/evidence links, inconsistent DOI and status, missing review scope, accidental sensitive content and altered digests. The release system must preserve separate approvals for public visibility and external posting.

Initially use a local, standard-library-only validator and avoid paid services or always-on CI. GitHub Actions, website deployment and posting integrations can be enabled after testing and approval. No workflow is active in this scaffold.
