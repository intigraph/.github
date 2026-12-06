# Quipu stack roadmap

Last updated 2026-12-05. This is where the work is pointed for the next six months,
with a tentative look at the rest of 2027. It is a statement of direction. Dates are
targets and will move.

Questions and ideas are welcome in [Discussions](https://github.com/intigraph/community/discussions).
Bugs and feature requests go on the repository they concern.

## Where this is going

The stack exists so that a crew of agents can do real work against a governed record.
Quipu holds what is known. Every request takes the same path, whether it is a release,
an alert or a request typed by a person:

<p align="center">
  <img src="assets/roadmap/ask-lifecycle.svg" width="900" alt="Animated: one ask traced through the stack. A request arrives from a person or an event. Seeds tracks it as a work item. The change wakes Chaski, which starts a job, and Shantytown starts an agent on the item. The agent, a model in its harness, sits at the centre. It is guided by Shuttle, which names the next step of the workflow and signs each one. It is informed by Quipu, which hands it a pendant holding only the knowledge this work item needs, and by Bobbin, which adds the code that matters. Each action it attempts is constrained by Yupana, which checks it against policy and allows, warns or refuses. Allowed actions run as Camayoc commands, as a CLI and MCP tools. A refused or failed call goes to Desire Path as a tool request. Each step and result is remembered in Quipu as facts with history. Rikuy shows people the result, and the result prompts the next ask."/>
</p>

Follow the dot. The agent in the middle is any model in any harness that speaks MCP. It
does not decide what it knows, what it may do or what comes next: the stack hands it
each of those for the work item it holds. Policy checks and signed workflows exist
today. Choosing an agent's knowledge and commands from its work item, and commands
declared as data, are planned: see [Next](#next-january-and-february-2027).

The stack follows the holon model being worked out in the [W3C Holon Community Group](https://www.w3.org/community/holon/), which Intigraph takes part in. In the group's working terms, applied to this stack:

> A holon is defined by its boundary. Its interior holds knowledge, events with fluents, and constraints, and outsiders see only a projection chosen by agent, context, time slice and credentials. A task pendant is exactly such a projection, and a file written from one is another.

<p align="center">
  <img src="assets/roadmap/holons-compose.svg" width="900" alt="Animated: the same ask, seen as holons. Five subgraphs sit inside one larger boundary: Policy kept by Yupana, Code by Bobbin and Yupana, Work by Seeds, Memory by Camayoc and Vocabulary by Quechua. One: each subgraph is a holon with its own store, writer and rules. Two: holons compose, and read together they are one graph. Three: a pendant is a projection that draws from Policy the rules that apply, from Code the files, and from Work the item's history. Four: the agent from the first diagram works inside that cut and nothing wider. Five: its result re-enters through one boundary, the Work graph, where shapes are checked. Six: status inside the Work graph is a fluent, where observations are added and the latest is the current value."/>
</p>

This is why the graph is split into subgraphs. Each one is a holon: it has its own store,
its own writer and its own rules, so a busy graph does not slow or block a quiet one.
Composed, they still read as one graph. The agent from the first diagram never sees the
whole: its pendant is a projection across several holons, and its result goes back
through one boundary, where that graph's shapes are checked. State that changes often,
such as a work item's status, is a fluent, so two writers add observations instead of
overwriting each other. Composed reads and shapes exist today. A store per graph,
fluents and task pendants are planned: see [Now](#now-december-2026).

Three ideas shape the six months:

1. **Separate stores, one view.** Each named graph gets its own store file and writer.
   The main view composes them, and local copies read where the reader is and merge back.
2. **Standing crew designs, ephemeral jobs execute.** Review, merge, CI follow-up and
   routine operations run as short event-triggered jobs. Nothing stays assigned to an
   agent that has stopped.
3. **Tools are data.** A domain's commands are declared once and generated as both a CLI
   and MCP tools. The work item an agent holds decides which of them it is handed.

## Timeline

<p align="center">
  <img src="assets/roadmap/timeline.svg" width="900" alt="Animated timeline, December 2026 to May 2027. Now is December, Next is January and February, Later is March to May. Quipu: faster reads in December; a store per graph from December to mid January; read standby and stream filters in January; local sync from mid January through February, then merge-back in March; search v2 in February; the data map in March and April. Agents: ephemeral jobs in December and January; Camayoc interfaces in January; Yupana grants in advise mode in February, then enforced in March; asks from a phone in March. Install: a nightly channel and auto-install in December; Shantytown on PyPI in February; domain kits in April and May; Debian and Homebrew packages in May."/>
</p>

## Now: December 2026

| Area | What | Where |
|---|---|---|
| Quipu | Bring the slow tail of reads under one second. Board-shaped queries, anti-joins and aggregates are the targets. | [quipu](https://github.com/intigraph/quipu) |
| Quipu | A store file and writer per named graph, composed into one read view. Ingest graphs first, then Seeds. | [design](https://github.com/intigraph/quipu/blob/main/docs/design/per-graph-writable-stores.md) |
| Quipu | Fluents: frequently changing values as append-only observations with a derived current value, so they merge without conflict. | [contract](https://github.com/intigraph/quipu/blob/main/docs/design/fluents-v1-contract.md) |
| Whole stack | Consumers read Quipu's change stream. Polling goes away. | [seeds](https://github.com/intigraph/seeds), [chaski](https://github.com/intigraph/chaski), [shantytown](https://github.com/intigraph/shantytown) |
| Shantytown | Ephemeral, event-triggered jobs for review, merge and CI follow-up. | [design](https://github.com/intigraph/shantytown/blob/main/docs/ephemeral-agents.md) |
| Tambo | A nightly channel, and every release installed on every host without an agent step. | [tambo](https://github.com/intigraph/tambo) |
| Quechua | Finish the move to `w3id.org/intigraph` identifiers. This is a breaking change, so it lands before more people depend on the old ones. | [quechua](https://github.com/intigraph/quechua) |

## Next: January and February 2027

| Area | What | Where |
|---|---|---|
| Quipu | A read standby that follows the change stream and takes reads if the primary stops. | [quipu](https://github.com/intigraph/quipu) |
| Quipu | Subscription filters by class, predicate and subject, so a consumer hears only what it asked for. | [quipu](https://github.com/intigraph/quipu) |
| Quipu | Local sync: a scoped copy that stays fresh from the stream, works offline and says how stale it is. | [design](https://github.com/intigraph/quipu/blob/main/docs/design/local-sync-mode.md) |
| Quipu | Search v2: keyword and semantic ranking with a configurable balance. | [quipu](https://github.com/intigraph/quipu) |
| Camayoc | **Interfaces.** Purpose-built commands declared in TOML or in the graph, generated as a CLI and as MCP tools, run through pluggable adapters: a graph write through shapes, a stored query, or an external CLI, MCP or HTTP call. Pendant declarations beside them: SPARQL or stored queries, with parameters the work item fills in, that cut the knowledge an agent is handed. | [camayoc](https://github.com/intigraph/camayoc) |
| Yupana | **Grants.** When a work item is assigned, Yupana resolves the policy, the pendant and the interface commands the agent receives. Declared scope templates match work items to grants and fix the item's fields into command arguments, heuristics fill the gaps without widening authority, and an administrator can assign or override one. Every command carries competency questions and every call leaves a signed receipt. Advise mode first. | [governance plane](https://github.com/intigraph/yupana/blob/main/docs/book/src/design/governance-plane.md) |
| Quipu, Shantytown | **Pendants that write files.** A pendant declares the files an agent needs (instructions, settings, tool lists, skills, a memory digest, project files); the client renders and writes them with a receipt, one owner per region, and drift reported. | [quipu](https://github.com/intigraph/quipu), [shantytown](https://github.com/intigraph/shantytown) |
| Desire Path | Feedback as data: missing commands, rejected calls and requests for more access are recorded and grouped, and a repeated pattern becomes a proposal. | [desire-path](https://github.com/intigraph/desire-path) |
| Camayoc | Connectors that generate infrastructure entities from Terraform and Ansible. | [ingress](https://github.com/intigraph/camayoc/blob/main/docs/design/ingress.md) |
| Shantytown | Published on PyPI. Tambo installs the crew runner along with the tools. | [shantytown](https://github.com/intigraph/shantytown) |
| Shantytown | **Jobs placed across hosts.** An ephemeral job can run on any peer host with a free slot, including a Windows machine through WSL2. A host its owner is using takes no new jobs, and a job lost when a host goes away is queued again. | [multi-host](https://github.com/intigraph/shantytown/blob/main/docs/multi-host.md) |

## Later: March to May 2027

| Area | What | Where |
|---|---|---|
| Quipu | Merge-back from local copies: a signed changeset merged three-way, with a conflict returned as a decision for a person. | [design](https://github.com/intigraph/quipu/blob/main/docs/design/local-sync-mode.md) |
| Quipu | A data map: Quipu as the catalog of where data lives, with a read-only tool that joins those locations and keeps provenance. | [quipu](https://github.com/intigraph/quipu) |
| Yupana | Grants enforced. A command that was not granted is absent from the agent's tool list, and every call leaves a signed action record. | [action certification](https://github.com/intigraph/yupana/blob/main/docs/action-certification.md) |
| Rikuy, Seeds | Asks: a decision for a person as a one-tap card with a default and an expiry. | [rikuy](https://github.com/intigraph/rikuy) |
| Shantytown, Quipu, Camayoc | **Portable crew.** A named crew member is a record in the graph, not a process on a machine. It can move to another host or another harness and continue from the same memory, work state and last handoff, with its files written from a pendant. A lease keeps one copy running, and the same move restarts a crew member on a standby host when its own host stops. The live conversation does not travel, so sessions are captured at every stop. | [shantytown](https://github.com/intigraph/shantytown), [camayoc](https://github.com/intigraph/camayoc) |
| Tambo | Domain kits: an interface, its shapes, its stored queries, a policy template and a pendant, installed together. | [tambo](https://github.com/intigraph/tambo) |
| Tambo | Debian and Homebrew packages. | [roadmap](https://github.com/intigraph/tambo/blob/main/docs/book/src/roadmap.md) |
| Whole stack | The clean-machine test grows from the tools to a working crew: the stack, one agent and one domain running in fifteen minutes. | [tambo](https://github.com/intigraph/tambo) |

## Exploring: June to December 2027

Tentative. These are directions being explored, not commitments. They are outside the
timeline above, and any of them may change shape or be dropped.

| Area | What | Where |
|---|---|---|
| Quipu Hub | A place to publish a knowledge store, propose changes to it and compose other people's stores, planned at `hub.intigraph.ai`. GitHub-backed first and public stores only: a store is a repository holding a pendant, and a change is a pull request checked against the store's shapes and merged with Quipu's merge driver. | [quipu](https://github.com/intigraph/quipu) |
| Camayoc, Quipu | A connector for chat apps (Claude, ChatGPT, Gemini): a small fixed set of tools that route to the commands and competency questions a pendant declares. A first private prototype loads Quipu's own repository pendant and answers its stored questions. | [camayoc](https://github.com/intigraph/camayoc) |
| Quipu | Pendants carry commands beside their stored questions, so a store describes what it can do as well as what it can answer. | [sharing](https://github.com/intigraph/quipu/blob/main/docs/book/src/sharing/index.md) |
| Quipu | Signatures on pendants, proposals and decisions as W3C Data Integrity proofs, so anyone can verify them with standard tools. | [signing plane](https://github.com/intigraph/quipu/blob/main/docs/design/signing-plane.md) |
| Quipu | Composition across stores with trust levels, reviewed concept mappings, and an edit routed back as one proposal to each store that owns the facts. | [cross-store links](https://github.com/intigraph/quipu/blob/main/docs/design/cross-store-links.md) |
| Whole stack | Per-user access using the read, append, write and control modes from Solid, with policy still aligned to ODRL. | [quipu](https://github.com/intigraph/quipu) |

## Sources

The ideas above lean on work by others. These are the places to check them.

- **Holon model.** [W3C Holon Community Group](https://www.w3.org/community/holon/) and its [repository](https://github.com/w3c-cg/holon). The wording of the quote follows Kurt Cagle's posts [What is a holon, exactly](https://theholonicweb.substack.com/p/what-is-a-holon-exactly) and [Holons are not graphs](https://theholonicweb.substack.com/p/holons-are-not-graphs), which the author marks as working definitions.
- **Commands.** [W3C Web of Things Thing Description](https://www.w3.org/TR/wot-thing-description/) for the shape of an action; the [Model Context Protocol](https://modelcontextprotocol.io/specification/latest) for tool definitions.
- **Policy.** [ODRL 2.2](https://www.w3.org/TR/odrl-model/) as the alignment target; [SHACL](https://www.w3.org/TR/shacl/) for shapes.
- **Receipts.** [PROV-O](https://www.w3.org/TR/prov-o/) and [Verifiable Credential Data Integrity](https://www.w3.org/TR/vc-data-integrity/).
- **Sharing and access.** [RDF Dataset Canonicalization](https://www.w3.org/TR/rdf-canon/) for a graph's canonical form; [Solid Web Access Control](https://solidproject.org/TR/wac) for access modes; [DCAT](https://www.w3.org/TR/vocab-dcat-3/) for describing a published store.
- **Quipu itself.** The preprint, [arXiv 2608.16813](https://arxiv.org/abs/2608.16813).

## How this file is kept

It is written by hand today. The plan is to generate it from the work items themselves,
so that it cannot drift from what is being built.
