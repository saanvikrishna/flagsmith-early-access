# How Early Access uses Flagsmith

Early Access has no storage and no service of its own. Every step of the job is a Flagsmith feature, reached through the Flagsmith CLI.

![Early Access stands on four Flagsmith features](assets/flagsmith-blocks.png)

## Feature by feature

| Flagsmith feature | Used for | Where in `ea.sh` |
|---|---|---|
| **Segments** | One segment per customer grant, named `ea-<flag>-<customer>`, with the rule `<trait> EQUAL <customer>`. Everyone in the customer gets the feature, including users who join later | `grant`, `revoke`, `graduate` |
| **Segment overrides** | Turn the feature ON for that segment only. The environment default stays as it is | `grant` |
| **Identity overrides** | A grant for one user (`user:<id>`) | `grant`, `revoke` |
| **Segment descriptions** | The record of the grant: `early-access; flag=<flag>; customer=<customer>; expires=<date>; issue=#<n>` | `grant`, `audit`, `expire` |
| **Evaluation** | The proof after every write: the target identity and a control identity from another customer are both evaluated on their persisted traits | `verify` |
| **Identities and traits** | Find who belongs to a customer, and pick a control user who does not | plan step |
| **Environments** | Each plan names the environment it will change | every command |
| **Flagsmith CLI v2** | All reads and writes, with `--json` output | every command |
| **`Flagsmith/setup-cli`** | Installs the CLI in the scheduled audit workflow with keyless OIDC | `assets/early-access-audit.yml` |

## The commands behind each step

```bash
# Plan (read only, one parallel batch)
flagsmith config --json
flagsmith feature get <flag> --json
flagsmith flag get <flag> --json
flagsmith flag list --feature <flag> --json
flagsmith flag list --feature <flag> --identities --json
flagsmith segment list --json
flagsmith api api/v1/environments/<key>/edge-identities/

# Change (after approval)
flagsmith segment create ea-<flag>-<customer> --rules '<rule json>' --description '<record>'
flagsmith flag update <flag> --enable --segment <segment id> --yes --no-input

# Check
flagsmith evaluate <flag> --identity <target> --json
flagsmith evaluate <flag> --identity <control> --json

# Undo or revoke
flagsmith flag delete <flag> --segment <segment id> --yes --no-input
flagsmith segment delete <segment id> --yes --no-input
```

## Why this needs Flagsmith

- **Scope.** A segment with one trait rule is what makes "this customer only" true. The skill never edits a default to get there.
- **Proof.** Evaluation answers the only question that matters after a write: who has the feature now. Checking a control identity from another customer is what catches a rule that is one step too wide.
- **Record.** The segment name and description carry the customer, the feature and the end date, so `audit` and `expire` work from Flagsmith itself with no database.
- **Control.** Every change is a CLI command, so it can be planned, approved, verified and undone.

Take Flagsmith away and none of the four is left.
