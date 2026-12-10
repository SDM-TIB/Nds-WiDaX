# Per-Organization Interoperability Reports

Independent interoperability-issue reports for each of the 5 organizations in the Nds-WiDaX LDM knowledge graph, assessed within each organization.

Note that "Organization" is here the LDM term for "research data repository" whose metadata are included in WiDaX (GRO.data from Göttingen University, Leibniz University Hannover, LeoPARD TU Braunschweig, osnaData from Osnabrück University, PubData from Leuphana University Lüneburg).

**SPARQL Endpoint:** `http://ndswidax11.test.service.tib.eu:8890/sparql`

**Engine:** Virtuoso

## Reports

| Organization | Datasets | Report |
|--------------|----------|--------|
| Goettingen   | 1482 | [goettingen_interoperability_report.md](goettingen_interoperability_report.md) |
| LUH          | 475  | [luh_interoperability_report.md](luh_interoperability_report.md) |
| Leopard      | 173  | [leopard_interoperability_report.md](leopard_interoperability_report.md) |
| Osnadata     | 79   | [osnadata_interoperability_report.md](osnadata_interoperability_report.md) |
| Leuphana     | 67   | [leuphana_interoperability_report.md](leuphana_interoperability_report.md) |

Each report contains:
- **(a)** the definition of the interoperability issue types relevant to that organization,
- **(b)** the SPARQL queries used to validate each issue type, and
- **(c)** the number of identified issues (with % of the organization's datasets).

## Shared Methodology

All reports use the same set of issue types and the same query patterns, parameterized by the
organization IRI:

```
?d a dcat:Dataset ;
   dct:publisher <http://ndswidax11.test.service.tib.eu/organization/<ORG>> .
```

### Issue types (common to all organizations)

| # | Issue Type | Property | Description |
|---|-----------|----------|-------------|
| 1 | Missing required property | `dct:*` / `dcat:*` | A dataset lacks a property expected by the LDM data model |
| 2 | Missing license | `dct:license` | No machine-readable license information (typo in the mappings) |
| 3 | Source URL with `%2F` | `dct:source` | IRI contains percent-encoded slash, breaking URL resolution |
| 4 | Duplicate / multiple source values | `dct:source` | Two `dct:source` values (for 4 orgs: same DOI URL with/without `%2F`; for LUH: two genuinely different URLs) |
| 5 | Identifier as literal | `dct:identifier` | Plain UUID string instead of an IRI |
| 6 | Temporal as empty blank node | `dct:temporal` | Blank node typed `dct:PeriodOfTime` with no `dct:start`/`dct:end` |
| 7 | Temporal/contactPoint node conflation | `dct:temporal` + `dcat:contactPoint` | Both point to the *same* blank node, typed as both `dct:PeriodOfTime` and `vcard:Organization`, with no useful properties |
| 8 | Missing distribution | `dcat:distribution` | No access to actual data files |
| 9 | Keyword as internal IRI without label | `dcat:keyword` | IRI on `ndswidax11.test.service.tib.eu` host with no `rdfs:label` |
| 10 | Missing keyword | `dcat:keyword` | No keyword values |
| 11 | Missing format | `dct:format` | No format information |

### Notes on Virtuoso SPARQL compatibility

- `isBlankNode(?x)` is not supported by the Virtuoso endpoint. Blank nodes are detected via
  `FILTER (!isIRI(?x)) . FILTER (!isLiteral(?x))`.
- `GROUP BY` on an aggregate expression (e.g., `GROUP BY (COUNT(?src))`) is not supported.
  A nested subquery with `GROUP BY ?d HAVING (COUNT(?src2) > 1)` is used instead.
- `COUNT(DISTINCT ?d)` is required when the outer pattern can multiply rows (e.g., joining
  `?d dct:source ?src` with a subquery over the same `?d`).

## Interoperability Summary

| Issue | Goettingen (1482) | LUH (475) | Leopard (173) | Osnadata (79) | Leuphana (67) |
|-------|-------------------|-----------|---------------|---------------|---------------|
| Missing `dct:description` | 1 | 24 | 2 | 0 | 0 |
| Missing `dct:license` | 1482 (100%) | 475 (100%) | 173 (100%) | 79 (100%) | 67 (100%) |
| Missing `dct:format` | 1482 (100%) | 475 (100%) | 173 (100%) | 79 (100%) | 67 (100%) |
| Missing `dcat:keyword` | 0 | 106 (22.3%) | 0 | 42 (53.2%) | 0 |
| Missing `dcat:distribution` | 1482 (100%) | 0 | 173 (100%) | 79 (100%) | 67 (100%) |
| License as literal | 0 | 0 | 0 | 0 | 0 |
| License as IRI | 0 | 0 | 0 | 0 | 0 |
| Source values with `%2F` | 1482 | 475 | 173 | 79 | 67 |
| Datasets with 2 `dct:source` | 1482 (100%) | 475 (100%) | 173 (100%) | 79 (100%) | 67 (100%) |
| 2 sources = same URL mod `%2F` | 1482 (100%) | 0 | 173 (100%) | 79 (100%) | 67 (100%) |
| Keyword IRIs without label | 4261 | 1701 | 1007 | 124 | 1360 |
| Identifier as literal | 1482 (100%) | 475 (100%) | 173 (100%) | 79 (100%) | 67 (100%) |
| Identifier as IRI | 0 | 0 | 0 | 0 | 0 |
| `dct:temporal` as blank node | 1482 (100%) | 475 (100%) | 173 (100%) | 79 (100%) | 67 (100%) |
| Temporal blank node, no start/end | 1482 (100%) | 475 (100%) | 173 (100%) | 79 (100%) | 67 (100%) |
| Temporal == contactPoint (same node) | 1482 (100%) | 475 (100%) | 173 (100%) | 79 (100%) | 67 (100%) |
| `dcat:distribution` values | 0 | 2549 | 0 | 0 | 0 |

### Successful Checks

| Issue | Goettingen (1482) | LUH (475) | Leopard (173) | Osnadata (79) | Leuphana (67) |
|-------|-------------------|-----------|---------------|---------------|---------------|
| Missing `dct:title` | 0 | 0 | 0 | 0 | 0 |
| Missing `dct:identifier` | 0 | 0 | 0 | 0 | 0 |
| Missing `dct:issued` | 0 | 0 | 0 | 0 | 0 |
| Missing `dct:modified` | 0 | 0 | 0 | 0 | 0 |
| Missing `dct:publisher` | 0 | 0 | 0 | 0 | 0 |
| Missing `dct:source` | 0 | 0 | 0 | 0 | 0 |
| Missing `dct:temporal` | 0 | 0 | 0 | 0 | 0 |
| Missing `dcat:contactPoint` | 0 | 0 | 0 | 0 | 0 |

### Cross-organization observations

1. **`dct:license` and `dct:format` are missing on 100% of datasets in all 5 organizations.**  
The RDFizer mappings define `dct:license` (from `license_id`/`license_url`), but no license values were materialized in the current graph version due to a typo in the server version of the mappings.

2. **`dcat:distribution` is present only for LUH** (2549 distributions).   
The other four organizations have no distribution nodes, so no file-level access is available. Discuss: Possibility to import files/resources from other repositories?

3. **All 5 organizations share the same structural issues:**  
   - `dct:identifier` is always a UUID literal (never an IRI).
   - `dct:temporal` is always an empty blank node (no `dct:start`/`dct:end`).
   - `dct:temporal` and `dcat:contactPoint` always point to the *same* blank node, typed as both `dct:PeriodOfTime` and `vcard:Organization`. Delete since we don't want a data-model conflation?
   - All `dcat:keyword` values are IRIs on the `ndswidax11.test.service.tib.eu` host with no
     `rdfs:label`.
   - All datasets have exactly 2 `dct:source` values.

4. **The `dct:source` pattern differs:**
   - Goettingen, Leopard, Osnadata, Leuphana: the two sources are the same DOI URL, one with
     `%2F` and one with `/` (redundant duplicate).
   - LUH: the two sources are genuinely different URLs (one DOI, one `data.uni-hannover.de`).

5. **Keyword coverage varies:** Osnadata has the highest missing-keyword rate (53.2%), LUH 22.3%,
   while Goettingen, Leopard, and Leuphana have 100% keyword coverage.