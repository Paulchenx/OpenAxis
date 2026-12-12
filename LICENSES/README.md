# Distribution guide

[Root notice](../LICENSE) · [Deutsch](DE.md) · [File map](files.csv)

| Scope in files.csv | Meaning |
|---|---|
| MIT | [MIT permission and copyright notice](MIT.txt). Commercial use and redistribution are permitted with the required notices. |
| Design | [Personal use terms](Personal-Use.md), subject to prior rights. |
| Reserved | Branding is reserved. See section 3 of the root notice. |
| Mixed | Read the root notice by content. Software examples remain MIT. Design descriptions have personal use terms. Embedded assets retain their own terms. |
| Policy | Policies, licence notices, templates and repository administration. Retain the applicable notices. |

## Packages

- **Tools** contains the Python calculators, tests, reference inputs and calculation guide. Its LICENSE is the original MIT notice.
- **CAD** contains the supplied example geometry and preview with the applicable notices. The MIT text is included for reference only. It does not grant MIT rights to the CAD example.
- **GitHub source archives** combine these categories. Read the root notice and the file map before reusing a file. The same applies to forks and clones.

The current scope applies to the present distribution. It does not retrospectively change earlier releases or remove rights previously granted. The public CAD generation scripts remain MIT software. No restriction is imposed solely because someone runs a tool.

## Maintainers

Add or update one entry per tracked file in files.csv. Run `python tools/distribution.py` from the repository root to check coverage. For this release, run `python tools/distribution.py --out ../packages` from a clean checkout after committing. The script reads committed files, creates two distinct packages and prints SHA-256 checksums. Review permissions and third-party rights manually before release. CI checks the file map and package boundaries only.
