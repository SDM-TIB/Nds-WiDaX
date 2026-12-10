# Interoperability issues in the LUH KG (Nds-WiDaX)

**SPARQL Endpoint:** `http://ndswidax11.test.service.tib.eu:8890/sparql`

**Organization IRI:** `<http://ndswidax11.test.service.tib.eu/organization/luh>`

**Total Datasets:** 475

## a) Definition of Interoperability Issue Types

| # | Issue Type | Description |
|---|-----------|-------------|
| 1 | Missing required property | A dataset lacks a property expected by the LDM data model (e.g., `dct:title`, `dct:license`, `dct:format`) |
| 2 | Missing license | `dct:license` is absent on all datasets, so no machine-readable license information is available |
| 3 | Source URL with percent-encoded slash | `dct:source` IRI contains `%2F` instead of `/`, breaking URL resolution |
| 4 | Multiple source values | A dataset has two genuinely different `dct:source` values (one DOI URL and one `data.uni-hannover.de` URL), creating ambiguity about the canonical source |
| 5 | Identifier as literal | `dct:identifier` is a plain UUID string instead of an IRI, limiting its use as a persistent identifier |
| 6 | Temporal as empty blank node | `dct:temporal` points to a blank node typed `dct:PeriodOfTime` but with no `dct:start`/`dct:end` values |
| 7 | Temporal/contactPoint node conflation | The `dct:temporal` and `dcat:contactPoint` values are the *same* blank node, typed as both `dct:PeriodOfTime` and `vcard:Organization`, with no useful properties |
| 8 | Missing keyword | A dataset has no `dcat:keyword` values |
| 9 | Keyword as internal IRI without label | `dcat:keyword` points to an IRI on the `ndswidax11.test.service.tib.eu` host that has no `rdfs:label`, making it non-resolvable and non-displayable |
| 10 | Missing format | `dct:format` is absent on all datasets |

## b) SPARQL Queries

### Query 0: Total number of datasets (475)

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
SELECT (COUNT(?d) AS ?total)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/luh> .
}
```

### Query 1: Datasets missing a required property (parameterized)

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
SELECT (COUNT(?d) AS ?count)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/luh> .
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
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/luh> .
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
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/luh> .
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
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/luh> .
  ?d dct:source ?src .
  {
    SELECT ?d (COUNT(?src2) AS ?n)
    WHERE { ?d dct:source ?src2 }
    GROUP BY ?d HAVING (COUNT(?src2) > 1)
  }
}
```

### Query 5: dcat:keyword values that are internal IRIs without a label

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT (COUNT(?kw) AS ?count)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/luh> .
  ?d dcat:keyword ?kw .
  FILTER (isIRI(?kw)) .
  FILTER (STRSTARTS(STR(?kw), "http://ndswidax11.test.service.tib.eu/")) .
  FILTER NOT EXISTS { ?kw rdfs:label ?l }
}
```

### Query 6: Datasets missing dcat:keyword

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
SELECT (COUNT(?d) AS ?count)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/luh> .
  FILTER NOT EXISTS { ?d dcat:keyword ?k }
}
```

### Query 7: dct:identifier values that are literals (not IRIs)

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
SELECT (COUNT(?d) AS ?count)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/luh> .
  ?d dct:identifier ?id .
  FILTER (isLiteral(?id))
}
```

### Query 8: dct:temporal values that are blank nodes (not IRIs or literals)

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
SELECT (COUNT(?d) AS ?count)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/luh> .
  ?d dct:temporal ?t .
  FILTER (!isIRI(?t)) .
  FILTER (!isLiteral(?t))
}
```

### Query 9: dct:temporal blank nodes that have no dct:start / dct:end

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
SELECT (COUNT(?d) AS ?count)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/luh> .
  ?d dct:temporal ?t .
  FILTER (!isIRI(?t)) .
  FILTER (!isLiteral(?t)) .
  FILTER NOT EXISTS { ?t dct:start ?s } .
  FILTER NOT EXISTS { ?t dct:end ?e }
}
```

### Query 10: Datasets where dct:temporal and dcat:contactPoint are the same node

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
SELECT (COUNT(?d) AS ?count)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/luh> .
  ?d dct:temporal ?t .
  ?d dcat:contactPoint ?cp .
  FILTER (?t = ?cp)
}
```

### Query 11: Datasets missing dct:format

```sparql
PREFIX dcat: <http://www.w3.org/ns/dcat#>
PREFIX dct:  <http://purl.org/dc/terms/>
SELECT (COUNT(?d) AS ?count)
WHERE {
  ?d a dcat:Dataset ;
     dct:publisher <http://ndswidax11.test.service.tib.eu/organization/luh> .
  FILTER NOT EXISTS { ?d dct:format ?f }
}
```

## c) Number of Identified Issues

| # | Issue | Count | % of 475 datasets |
|---|-------|-------|-------------------|
| 1 | Missing `dct:title` | 0 | 0.0% |
| 2 | Missing `dct:description` | 24 | 5.1% |
| 3 | Missing `dct:license` | 475 | 100.0% |
| 4 | Missing `dct:identifier` | 0 | 0.0% |
| 5 | Missing `dct:issued` | 0 | 0.0% |
| 6 | Missing `dct:modified` | 0 | 0.0% |
| 7 | Missing `dct:publisher` | 0 | 0.0% |
| 8 | Missing `dct:source` | 0 | 0.0% |
| 9 | Missing `dct:temporal` | 0 | 0.0% |
| 10 | Missing `dct:format` | 475 | 100.0% |
| 11 | Missing `dcat:keyword` | 106 | 22.3% |
| 12 | Missing `dcat:distribution` | 0 | 0.0% |
| 13 | Missing `dcat:contactPoint` | 0 | 0.0% |
| 14 | License as literal (not IRI) | 0 | 0.0% |
| 15 | License as IRI | 0 | 0.0% |
| 16 | Source URL with %2F encoded slash (values) | 475 | 50.0% of values |
| 17 | Datasets with multiple `dct:source` values | 475 | 100.0% |
| 18 | Keyword as internal IRI without label (values) | 1701 | 100.0% of values |
| 19 | Identifier as literal (not IRI) | 475 | 100.0% |
| 20 | Identifier as IRI | 0 | 0.0% |
| 21 | `dct:temporal` as blank node | 475 | 100.0% |
| 22 | `dct:temporal` blank node with no start/end | 475 | 100.0% |
| 23 | `dct:temporal` and `dcat:contactPoint` are the same node | 475 | 100.0% |
| 24 | `dcat:distribution` values | 2549 | 5.4 per dataset |

### Findings

1. **All 475 datasets are missing `dct:license` and `dct:format`.** No machine-readable license or format information is available for any LUH dataset.

2. **All 475 datasets have exactly 2 `dct:source` values, but they are two genuinely different URLs** — one DOI URL (e.g., `https://doi.org/10.25835%2Fq5jd6hkj`) and one `data.uni-hannover.de` URL (e.g., `https://data.uni-hannover.de/dataset/machine-and-tool-ontology`). This is a design choice but creates ambiguity about which is the canonical source. Unlike the other four organizations, LUH's two sources are *not* duplicates of the same URL.

3. **Half of the `dct:source` values (475 of 950) contain `%2F`** (the DOI URLs), while the other half (the `data.uni-hannover.de` URLs) do not. The `%2F` variant breaks URL resolution.

4. **All 475 `dct:identifier` values are plain UUID literals** (e.g., `010ca220-3f23-4601-864b-384b023f683a`) rather than IRIs, limiting their use as persistent, resolvable identifiers.

5. **All 475 `dct:temporal` values are blank nodes** typed `dct:PeriodOfTime` but with no `dct:start` or `dct:end` values, so they carry no temporal information.

6. **The `dct:temporal` and `dcat:contactPoint` values are the same blank node** for all 475 datasets. This node is typed as both `dct:PeriodOfTime` and `vcard:Organization` but has no other properties. This is a clear data-model conflation.

7. **106 datasets (22.3%) are missing `dcat:keyword`**, and all 1701 keyword values that do exist are IRIs on the `ndswidax11.test.service.tib.eu` host with no `rdfs:label`.

8. **24 datasets (5.1%) are missing `dct:description`** (94.9% coverage).

9. **LUH is the only organization with `dcat:distribution` values** (2549 distributions across 475 datasets, ~5.4 per dataset), providing access to actual data files.