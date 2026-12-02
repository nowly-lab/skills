# Domain model data format

The product's domain model is a set of JSON files. `npx -y -p github:nowly-lab/mcp event-storming-mcp` validates them and renders the HTML pages (the format is maintained with the tool, in its `docs/data-format.md`). Edit only the JSON; never edit the generated HTML.

```text
<model-dir>/                # the product's model directory (see SKILL.md: Where the model lives)
  data/
    big-picture.json        # required
    domain-glossary.json    # required
    workflow-models.json    # required
    context-map.json        # required
    daci.json               # optional: who decides, per bounded context
  index.html                # generated
  big-picture.html          # generated
  domain-glossary.html      # generated
  event-command-map.html    # generated from big-picture.json (no data file of its own)
  workflow-models.html      # generated
  context-map.html          # generated
  daci.html                 # generated only when data/daci.json exists
```

Unknown keys are errors. IDs use `[a-z0-9-]` and start with a letter. Text is plain text; HTML in text is escaped.

## Shared parts

Every data file has:

| Key | Type | Meaning |
| --- | --- | --- |
| `schema` | string | `"<file-name>/v1"`, for example `"big-picture/v1"` |
| `title` | string | Page title |
| `summary` | string, optional | One or two sentences under the title |
| `checked` | object | `{ "revision": "<git sha or ref>", "date": "YYYY-MM-DD" }`: the product revision the model was checked against |

`changed` (optional boolean wherever it appears) marks what the current plan adds or changes: a sticky, a glossary term, a lifecycle state, transition or rejection, a context or a relation. Each page lists the marked items at the top and makes them pulse; a checkbox there turns the pulsing off. Pages also light up what refers to a changed sticky without its own mark: a glossary term naming it in `nodes`, an event and command map row containing it, a transition or rejection whose `on` is it. Planning clears the previous plan's marks in every file before setting its own.

`evidence` (optional wherever it appears) is a list of `{ "path", "symbol"?, "role"?, "note"? }`:

- `path`: file path relative to the product repository root. Planning may name a path that does not exist yet.
- `symbol`: a name that must appear in that file (function, type, test name).
- `role`: one of `entry`, `rule`, `contract`, `persistence`, `consumer`, `ui`, `test`, `source`.
- `note`: why this file supports the item.

There is no path state field. `check --repo <product-root>` fails when a `path` is missing or its `symbol` is not in the file, so planned paths are proved by the implementation before the PR.

## big-picture.json

| Key | Type | Meaning |
| --- | --- | --- |
| `product` | string, optional | Product name shown in every page header (defaults to `title`) |
| `domains` | list | `{ "id", "name", "note"? }`. Drawn as an ellipse around its stickies, or as a horizontal lane when `phases` is set. |
| `phases` | list, optional | `{ "id", "name", "note"? }`, in business-time order: the timeline's phases ("店で調べる", "仕入れを決める", …). With phases the board draws each domain as a lane and each phase as a column from left to right, and events sit in their phase's column. Without phases the board is drawn as before. |
| `nodes` | list | Stickies (below) |
| `edges` | list | `{ "from", "to", "kind" }`; `kind` is `flow` (solid arrow, what happens next) or `result` (dotted arrow, an event updates a read model) |

Sticky (`nodes[]`):

| Key | Type | Meaning |
| --- | --- | --- |
| `id` | string | Unique within the file |
| `type` | enum | `actor`, `command`, `event`, `policy`, `readModel`, `aggregate`, `external`, `hotspot` |
| `domain` | string | A `domains[].id` |
| `text` | string | Sticky text. Events are past-tense business facts; commands are requests; policies are the condition only ("〜されたら", "〜の場合"); aggregates are nouns ("在庫"). |
| `execution` | enum | Policies only, required: `sync`, `async`, `scheduled`, `external` |
| `invariants` | list of strings, optional | Aggregates only: the rules the aggregate always keeps ("在庫数は0以上") |
| `attach` | object, optional | `{ "to": "<node id>", "pos": "above" \| "below" \| "above-left" \| "above-right" \| "below-left" \| "below-right" }`: place this note right next to another note (a 10 px gap, never on top of it; several in one position stack away from the host) instead of placing it in the flow. Typical for `external`, `hotspot` and a `readModel` with no incoming `result` edge (a read model is attached only to the `actor` or `command` that uses it). An `aggregate` is never attached. The host must not itself be attached. |
| `at` | object, optional | `{ "x": <number>, "y": <number> }`, each from 0 to 20000: where a person put this sticky on the board (board pixels from the top-left corner), by dragging it on the live board or with the `moveNode` op. The board draws it there, above the others, and the stickies attached to it move with it unless they have their own `at`; stickies without `at` keep the automatic layout, and lanes, phase columns and domain rings stay where the automatic layout draws them. Removing `at` returns the sticky to the automatic layout. |
| `changed` | boolean, optional | `true` marks a sticky that the current plan adds or changes. Planning clears the previous plan's marks before setting its own. |
| `note` | string, optional | Extra detail shown in the side panel |
| `evidence` | list, optional | See shared parts |
| `phase` | string, optional | A `phases[].id`: the timeline phase this sticky belongs to. Required on every event when `phases` is set; other stickies may leave it out and take the phase of the next event along their `flow` edges (else the previous one; else a leading 区切りなし column). Not allowed on an attached sticky, which sits with its host. |

Rules:

- Edges connect stickies in the flow; neither end may be an attached sticky, except that a `result` edge may point at an attached `readModel`.
- A `result` edge starts at an `event` and ends at a `readModel`.
- Every `readModel` is something an actor looks at to decide the next command. In the flow it has an incoming `result` edge from an `event` and outgoing `flow` edges only to the `actor` or `command` that uses it (`event ⇢ readModel → actor → command`); attached, it is stuck on that `actor` or `command`. A result, log or output that nobody uses to decide is not a read model: leave it off the board.
- An actor starts a flow inside its own domain. When the same person acts in several domains, give each domain its own actor sticky; link domains with `flow` edges from an event to the next domain's actor, policy or command.
- Every `policy` has an incoming edge from an `event` (a `scheduled` policy may have none: it starts from the clock) and an outgoing edge to a `command`, or to an `actor` that issues a `command` when a person decides.
- Every `aggregate` sits in the flow: an incoming edge from a `command` and an outgoing edge to an `event`.
- Every state-changing `command` reaches an `event` through its outgoing `flow` edges.
- With `phases`, time runs left to right: following `flow` edges from an event, the next event is never in an earlier phase. An unknown or repeated phase id is a structural error; a missing event phase or a backward flow is a rule warning.

`event-command-map.html` is derived from these stickies and edges: (read model →) actor or policy → command → aggregate (with its invariants) or external system → event, and event → policy (with execution) → (actor →) command.

## domain-glossary.json

`terms[]`: `{ "term", "meaning", "code"?: [string], "nodes"?: [node id from big-picture], "changed"?, "evidence"? }`. Terms are unique.

## workflow-models.json

`lifecycles[]`:

| Key | Type | Meaning |
| --- | --- | --- |
| `id`, `name` | string | |
| `domain` | string, optional | A big-picture domain id |
| `summary` | string, optional | |
| `states` | list | `{ "id", "name", "initial"?: true, "final"?: true, "changed"? }`; exactly one initial state |
| `transitions` | list | `{ "from", "on", "to", "guard"?, "effect"?, "changed"?, "evidence"? }`; `on` is the id of a big-picture `command` or `event` |
| `rejections` | list | `{ "state", "on", "kind": "invalid" \| "ignored", "reason", "changed"? }`: that command or event is refused (`invalid`) or accepted as a no-op (`ignored`) in that state |

There is no separate trigger list: the matrix columns are the commands and events that `on` names. Something driven by time is a command issued by a `scheduled` policy. The page draws the state diagram, the transition table and the state × command/event matrix (rejections show there with their reason) from the same data. A pair with neither a transition nor a rejection shows as "未定義"; decide it or record a hotspot. The same pair may not be both a transition and a rejection.

## context-map.json

| Key | Type | Meaning |
| --- | --- | --- |
| `contexts` | list | `{ "id", "name", "tech"?, "responsibility", "owns": [string], "contract": [string], "guarantees"?: [string], "domains"?: [big-picture domain id], "changed"?, "evidence"? }` |
| `relations` | list | `{ "from", "to", "label", "changed"? }` between context ids |

## daci.json

Optional. Who drives, decides, contributes and is informed ([DACI](https://www.atlassian.com/team-playbook/plays/daci)) for each bounded context of `context-map.json`, so that a person or an agent about to ask a question knows whom to ask: the Approver decides, the Driver knows how the work goes. Without this file the model validates and renders exactly as before, with no `daci.html`. People are free text: a name or a role (`"田中"`, `"PdM"`).

`schema` is `"daci/v1"`. `contexts[]`:

| Key | Type | Meaning |
| --- | --- | --- |
| `context` | string | A `context-map.json` context id. Each context appears at most once |
| `driver` | string, optional | Drives the work and gathers the input |
| `approver` | string | Decides: exactly one person or role, not blank |
| `contributors`, `informed` | [string], optional | Asked for input; told about the decision |
| `note`, `changed` | optional | |
| `decisions` | list, optional | `{ "id", "topic", "driver"?, "approver"?, "contributors"?, "informed"?, "nodes"?: [big-picture node id], "terms"?: [glossary term], "note"?, "changed"? }`: a topic inside the context where some roles differ. Only the roles written override the context's; ids are unique within the context |

Structural errors (the file cannot be saved): an unknown or repeated context, a blank or missing `approver`, a repeated decision id, unknown `nodes` or `terms`. Rule warning: a decision's sticky outside the context's `domains`. A context with no entry is shown as 「未設定」 on `daci.html`; it is not an error.

The MCP tool `who_to_ask` reads this file: given a sticky, a glossary term, a file path or words, it follows them to the bounded context (through the sticky's domain, the term's stickies, evidence paths or text) and returns that context's roles. Where a decision names the sticky or lists the term, that decision's roles (written over the context's) are returned for that context instead of the context's own. A path matches evidence that is the same file, or a folder written with a trailing `/` (`"src/billing/"`) that holds the file. Deleting a sticky also takes it out of the decisions that name it. To drop the whole table, delete `data/daci.json` or restore a version from before it.
