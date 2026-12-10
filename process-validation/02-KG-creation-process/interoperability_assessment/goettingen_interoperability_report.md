# Interoperability issues in the Goettingen KG (Nds-WiDaX)

**SPARQL Endpoint:** `http://ndswidax11.test.service.tib.eu:8890/sparql`

**Organization IRI:** `<http://ndswidax11.test.service.tib.eu/organization/goettingen>`

**Total Datasets:** 1482

## a) Definition of Interoperability Issue Types

| # | Issue Type | Description |
|---|-----------|-------------|
| 1 | Missing required property | A dataset lacks a property expected by the LDM data model (e.g., `dct:title`, `dct:license`, `dct:format`) |
| 2 | Missing license | `dct:license` is absent on all datasets, so no machine-readable license information is available |
| 3 | Source URL with percent-encoded slash | `dct:source` IRI contains `%2F` instead of `/`, breaking URL resolution |
| 4 | Duplicate source values | A dataset has two `dct:source` values that are the same DOI URL, one with `%2F` and one with `/` (redundant, not two distinct sources) |
| 5 | Identifier as literal | `dct:identifier` is a plain UUID string instead of an IRI, limiting its use as a persistent identifier |
| 6 | Temporal as empty blank node | `dct:temporal` points to a blank node typed `dct:PeriodOfTime` but with no `dct:start`/`dct:end` values |
| 7 | Temporal/contactPoint node conflation | The `dct:temporal` and `dcat:contactPoint` values are the *same* blank node, typed as both `dct:PeriodOfTime` and `vcard:Organization`, with no useful properties |
| 8 | Missing distribution | A dataset has no `dcat:distribution` (no access to actual data files) |
| 9 | Keyword as internal IRI without label | `dcat:keyword` points to an IRI on the `ndswidax11.test.service.tib.eu` host that has no `rdfs:label`, making it non-resolvable and non-displayable |
| 10 | Missing keyword | A dataset has no `dcat:keyword` values |
| 11 | Missing format | `dct:format` is absent on all datasets |

## b) SPARQL Queries

### Query 0: Total number of datasets (1482)

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
SELECT (COUNT(?d) AS ?total)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/goettingen> .
}
```

### Query 1: Datasets missing a required property (parameterized)

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
SELECT (COUNT(?d) AS ?count)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/goettingen> .
  FILTER NOT EXISTS { ?d dct:title ?v }
}
```

*Replace `dct:title` with one of: `dct:description`, `dct:license`, `dct:identifier`, `dct:issued`, `dct:modified`, `dct:publisher`, `dct:source`, `dct:temporal`, `dct:format`, `dcat:keyword`, `dcat:distribution`, `dcat:contactPoint`.*

### Query 2: License values that are literals vs IRIs

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
SELECT ?license (COUNT(?d) AS ?count)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/goettingen> .
  ?d dct:license ?license .
  FILTER (isLiteral(?license))   # or FILTER (isIRI(?license))
}
GROUP BY ?license ORDER BY DESC(?count)
```

### Query 3: Source URLs with percent-encoded slash (%2F)

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
SELECT (COUNT(?d) AS ?count)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/goettingen> .
  ?d dct:source ?src .
  FILTER (isIRI(?src)) .
  FILTER (CONTAINS(STR(?src), "%2F"))
}
```

### Query 4: Datasets with multiple dct:source values

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
SELECT (COUNT(DISTINCT ?d) AS ?count)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/goettingen> .
  ?d dct:source ?src .
  {
    SELECT ?d (COUNT(?src2) AS ?n)
    WHERE { ?d dct:source ?src2 }
    GROUP BY ?d HAVING (COUNT(?src2) > 1)
  }
}
```

### Query 5: Datasets whose two dct:source values are the same URL modulo %2F

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
SELECT (COUNT(DISTINCT ?d) AS ?count)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/goettingen> .
  ?d dct:source ?s1 .
  ?d dct:source ?s2 .
  FILTER (?s1 != ?s2) .
  FILTER (REPLACE(STR(?s1), "%2F", "/") = REPLACE(STR(?s2), "%2F", "/"))
}
```

### Query 6: dcat:keyword values that are internal IRIs without a label

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT (COUNT(?kw) AS ?count)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/goettingen> .
  ?d dcat:keyword ?kw .
  FILTER (isIRI(?kw)) .
  FILTER (STRSTARTS(STR(?kw), "http://ndswidax11.test.service.tib.eu/")) .
  FILTER NOT EXISTS { ?kw rdfs:label ?l }
}
```

### Query 7: Datasets missing dcat:keyword

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
SELECT (COUNT(?d) AS ?count)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/goettingen> .
  FILTER NOT EXISTS { ?d dcat:keyword ?k }
}
```

### Query 8: dct:identifier values that are literals (not IRIs)

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
SELECT (COUNT(?d) AS ?count)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/goettingen> .
  ?d dct:identifier ?id .
  FILTER (isLiteral(?id))
}
```

### Query 9: dct:temporal values that are blank nodes (not IRIs or literals)

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
SELECT (COUNT(?d) AS ?count)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/goettingen> .
  ?d dct:temporal ?t .
  FILTER (!isIRI(?t)) .
  FILTER (!isLiteral(?t))
}
```

### Query 10: dct:temporal blank nodes that have no dct:start / dct:end

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
SELECT (COUNT(?d) AS ?count)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/goettingen> .
  ?d dct:temporal ?t .
  FILTER (!isIRI(?t)) .
  FILTER (!isLiteral(?t)) .
  FILTER NOT EXISTS { ?t dct:start ?s } .
  FILTER NOT EXISTS { ?t dct:end ?e }
}
```

### Query 11: Datasets where dct:temporal and dcat:contactPoint are the same node

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
SELECT (COUNT(?d) AS ?count)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/goettingen> .
  ?d dct:temporal ?t .
  ?d dcat:contactPoint ?cp .
  FILTER (?t = ?cp)
}
```

### Query 12: Datasets missing dcat:distribution

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
SELECT (COUNT(?d) AS ?count)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/goettingen> .
  FILTER NOT EXISTS { ?d dcat:distribution ?d2 }
}
```

### Query 13: Datasets missing dct:format

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
SELECT (COUNT(?d) AS ?count)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/goettingen> .
  FILTER NOT EXISTS { ?d dct:format ?f }
}
```

## c) Number of Identified Issues

| # | Issue | Count | % of 1482 datasets |
|---|-------|-------|--------------------|
| 1 | Missing `dct:title` | 0 | 0.0% |
| 2 | Missing `dct:description` | 1 | 0.1% |
| 3 | Missing `dct:license` | 1482 | 100.0% |
| 4 | Missing `dct:identifier` | 0 | 0.0% |
| 5 | Missing `dct:issued` | 0 | 0.0% |
| 6 | Missing `dct:modified` | 0 | 0.0% |
| 7 | Missing `dct:publisher` | 0 | 0.0% |
| 8 | Missing `dct:source` | 0 | 0.0% |
| 9 | Missing `dct:temporal` | 0 | 0.0% |
| 10 | Missing `dct:format` | 1482 | 100.0% |
| 11 | Missing `dcat:keyword` | 0 | 0.0% |
| 12 | Missing `dcat:distribution` | 1482 | 100.0% |
| 13 | Missing `dcat:contactPoint` | 0 | 0.0% |
| 14 | License as literal (not IRI) | 0 | 0.0% |
| 15 | License as IRI | 0 | 0.0% |
| 16 | Source URL with %2F encoded slash (values) | 1482 | 100.0% of values |
| 17 | Datasets with multiple `dct:source` values | 1482 | 100.0% |
| 18 | Datasets whose 2 sources are the same URL modulo %2F | 1482 | 100.0% |
| 19 | Keyword as internal IRI without label (values) | 4261 | 100.0% of values |
| 20 | Identifier as literal (not IRI) | 1482 | 100.0% |
| 21 | Identifier as IRI | 0 | 0.0% |
| 22 | `dct:temporal` as blank node | 1482 | 100.0% |
| 23 | `dct:temporal` blank node with no start/end | 1482 | 100.0% |
| 24 | `dct:temporal` and `dcat:contactPoint` are the same node | 1482 | 100.0% |
| 25 | `dcat:distribution` values | 0 | 0.0% |

### Findings

1. **All 1482 datasets are missing `dct:license`, `dct:format`, and `dcat:distribution`.** No machine-readable license, format, or file-access information is available for any Goettingen dataset.

2. **All 1482 datasets have exactly 2 `dct:source` values, but they are the same DOI URL** — one with `%2F` (percent-encoded slash) and one with `/`. This is a redundant duplicate, not two distinct sources. The `%2F` variant breaks URL resolution.

3. **All 1482 `dct:identifier` values are plain UUID literals** (e.g., `00100a0d-bd07-42b3-b8e9-e6a0e3be055b`) rather than IRIs, limiting their use as persistent, resolvable identifiers.

4. **All 1482 `dct:temporal` values are blank nodes** typed `dct:PeriodOfTime` but with no `dct:start` or `dct:end` values, so they carry no temporal information.

5. **The `dct:temporal` and `dcat:contactPoint` values are the same blank node** for all 1482 datasets. This node is typed as both `dct:PeriodOfTime` and `vcard:Organization` but has no other properties (no `vcard:fn`, no `dct:start`/`dct:end`, no `vcard:hasEmail`). This is a clear data-model conflation: a temporal period and a contact point should be distinct entities.

6. **All 4261 `dcat:keyword` values are IRIs on the `ndswidax11.test.service.tib.eu` host** with no `rdfs:label`, making them non-resolvable externally and non-displayable in a UI.

7. **Only 1 dataset is missing `dct:description`** (99.9% coverage), and all datasets have `dct:title`, `dct:issued`, `dct:modified`, `dct:publisher`, `dct:source`, `dct:temporal`, `dcat:keyword`, and `dcat:contactPoint`.