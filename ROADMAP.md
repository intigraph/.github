# Quipu stack roadmap

Last updated 2026-11-26. This is where the work is pointed for the next six months.
It is a statement of direction. Dates are targets and will move.

Questions and ideas are welcome in [Discussions](https://github.com/intigraph/community/discussions).
Bugs and feature requests go on the repository they concern.

## Where this is going

The stack exists so that a crew of agents can do real work against a governed record.
Quipu holds what is known. Every request takes the same path, whether it is a release,
an alert or a request typed by a person:

<p align="center">
  <img src="assets/roadmap/stack-and-model.svg" width="900" alt="Animated: one loop of six steps. A request arrives from a person, an event or a schedule. Seeds records a work item. Chaski starts a job on the agent platform, where Shantytown runs the crew and Shuttle signs the steps. Yupana supplies policy, Camayoc memory and commands, Bobbin code context, and Desire Path turns failures into requests. The model, any LLM in its harness, acts only through what it is handed. The result is remembered as facts in Quipu. Quechua supplies vocabulary, Rikuy shows people a live brief, and Tambo installs every piece."/>
</p>

The loop is Ask, work item, recruit, grant, act, remember, and what is remembered feeds
the next request. The model can be any LLM in any harness that speaks MCP. The grant
step, and commands declared as data, are planned: see [Next](#next-january-and-february-2027).

The stack follows the holon model being worked out in the [W3C Holon Community Group](https://www.w3.org/community/holon/), which Intigraph takes part in. In the group's working terms, applied to this stack:

> A holon is defined by its boundary. Its interior holds knowledge, events with fluents, and constraints, and outsiders see only a projection chosen by agent, context, time slice and credentials. A task pendant is exactly such a projection, and a file written from one is another.

<p align="center">
  <img src="assets/roadmap/holon-map.svg" width="900" alt="Animated: a holon drawn as a boundary around knowledge, events and fluents, and constraints, inside a larger holon, with a projection reaching an outsider. Each part maps to Quipu. Boundary: a named graph with its own store and writer, in part today. Knowledge: facts with history, today. Events and fluents: append-only observations with one derived current value, planned. Constraints: shapes and policy checked at the write gate, today. Projection: a pendant, a cut by agent, context, time and credentials, in part today. Part and whole: many stores composed into one view and merged back, in part today."/>
</p>

Composable graphs are how the stack draws a holon's boundary: a graph that can be stored,
governed, shared and merged on its own, and still read as part of a larger one. Fluents
are how its state changes over time without two writers colliding.

Three ideas shape the six months:

1. **Separate stores, one view.** Each named graph gets its own store file and writer.
   The main view composes them, and local copies read where the reader is and merge back.
2. **Standing crew designs, ephemeral jobs execute.** Review, merge, CI follow-up and
   routine operations run as short event-triggered jobs. Nothing stays assigned to an
   agent that has stopped.
3. **Tools are data.** A domain's commands are declared once and generated as both a CLI
   and MCP tools. The work item an agent holds decides which of them it is handed.

## Timeline

```mermaid
gantt
    dateFormat YYYY-MM-DD
    axisFormat %b
    section Quipu
    Read tail latency                 :2026-12-01, 31d
    A store per graph                 :2026-12-01, 45d
    Read standby and stream filters    :2027-01-01, 31d
    Local sync and merge-back         :2027-01-15, 75d
    Hybrid search                     :2027-02-01, 28d
    Data map                          :2027-03-01, 61d
    section Agents
    Ephemeral jobs                    :2026-12-01, 62d
    Camayoc interfaces                :2027-01-01, 31d
    Yupana grants (advise then enforce) :2027-02-01, 59d
    Asks from a phone                 :2027-03-01, 31d
    section Install
    Nightly channel and auto-install   :2026-12-01, 31d
    Shantytown on PyPI                :2027-02-01, 28d
    Domain kits                       :2027-04-01, 61d
    Debian and Homebrew               :2027-05-01, 31d
```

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

## Later: March to May 2027

| Area | What | Where |
|---|---|---|
| Quipu | Merge-back from local copies: a signed changeset merged three-way, with a conflict returned as a decision for a person. | [design](https://github.com/intigraph/quipu/blob/main/docs/design/local-sync-mode.md) |
| Quipu | A data map: Quipu as the catalog of where data lives, with a read-only tool that joins those locations and keeps provenance. | [quipu](https://github.com/intigraph/quipu) |
| Yupana | Grants enforced. A command that was not granted is absent from the agent's tool list, and every call leaves a signed action record. | [action certification](https://github.com/intigraph/yupana/blob/main/docs/action-certification.md) |
| Rikuy, Seeds | Asks: a decision for a person as a one-tap card with a default and an expiry. | [rikuy](https://github.com/intigraph/rikuy) |
| Tambo | Domain kits: an interface, its shapes, its stored queries, a policy template and a pendant, installed together. | [tambo](https://github.com/intigraph/tambo) |
| Tambo | Debian and Homebrew packages. | [roadmap](https://github.com/intigraph/tambo/blob/main/docs/book/src/roadmap.md) |
| Whole stack | The clean-machine test grows from the tools to a working crew: the stack, one agent and one domain running in fifteen minutes. | [tambo](https://github.com/intigraph/tambo) |

## Sources

The ideas above lean on work by others. These are the places to check them.

- **Holon model.** [W3C Holon Community Group](https://www.w3.org/community/holon/) and its [repository](https://github.com/w3c-cg/holon). The wording of the quote follows Kurt Cagle's posts [What is a holon, exactly](https://theholonicweb.substack.com/p/what-is-a-holon-exactly) and [Holons are not graphs](https://theholonicweb.substack.com/p/holons-are-not-graphs), which the author marks as working definitions.
- **Commands.** [W3C Web of Things Thing Description](https://www.w3.org/TR/wot-thing-description/) for the shape of an action; the [Model Context Protocol](https://modelcontextprotocol.io/specification/latest) for tool definitions.
- **Policy.** [ODRL 2.2](https://www.w3.org/TR/odrl-model/) as the alignment target; [SHACL](https://www.w3.org/TR/shacl/) for shapes.
- **Receipts.** [PROV-O](https://www.w3.org/TR/prov-o/) and [Verifiable Credential Data Integrity](https://www.w3.org/TR/vc-data-integrity/).
- **Quipu itself.** The preprint, [arXiv 2608.16813](https://arxiv.org/abs/2608.16813).

## How this file is kept

It is written by hand today. The plan is to generate it from the work items themselves,
so that it cannot drift from what is being built.
