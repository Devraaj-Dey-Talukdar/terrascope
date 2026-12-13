# Data Governance and Provenance

## Rules

1. **Check terms before collection.** Confirm API terms, attribution, redistribution and derived-data restrictions.
2. **Do not bypass access controls.** Use official portals, published APIs and permitted downloads.
3. **Separate price concepts.** Transaction values, government valuation benchmarks and advertised prices are different measures.
4. **Preserve provenance.** Record source identifiers, URLs, acquisition dates, licensing, transformations and quality notes.
5. **Protect sensitive records.** Do not publish identifiable owner, buyer, seller, phone, email or document information. Prefer aggregation and minimization.
6. **Minimize credentials.** Keep API keys and database passwords in ignored local environment variables or a secrets manager.
7. **Respect dataset licences.** Raw and derived data may have different reuse restrictions. Review each source independently.
8. **Version large data separately.** Do not add raw satellite scenes or bulk geospatial files to ordinary Git history.

## Candidate source register

| Theme | Candidate source | Initial use | Access / licence review |
|---|---|---|---|
| Roads, buildings, POIs | OpenStreetMap | Infrastructure and amenity features | ODbL attribution and database-use obligations |
| Satellite imagery | Copernicus Sentinel-2 | Vegetation, built-up and land-cover indicators | Copernicus data terms and product metadata |
| Historical imagery | USGS Landsat | Long-run land-cover analysis | USGS data policy and product metadata |
| Demographics | Census of India | Population and household context | Source terms, vintage and aggregation level |
| Population grids | WorldPop | Supplementary gridded population estimates | Dataset-specific licence and methodology |
| Planning layers | KMDA / government portals | Land use and infrastructure context | Source-specific availability and terms |
| Property observations | West Bengal Registration / lawful market sources | Price target and benchmark audit | Access conditions, privacy and permitted reuse |

This table is a candidate register, not confirmation that every dataset is downloadable or available through an API.

## Price-data handling

- Store the price basis on every observation.
- Store currency, unit, area basis, property type, date and location quality.
- Record whether a value is a registered transaction, guideline value or seller asking price.
- Do not infer an actual transaction from a listing that is marked sold unless a reliable transaction source supports it.
- Document filtering, outlier treatment and currency/unit conversions.
- Avoid exposing precise locations for sensitive records where aggregation or spatial displacement is more appropriate.
