# EMSR847 Tropical Cyclone Melissa in the Caribbean: physiography

The physiography layers (`physiographyL`) of the Copernicus EMS Rapid Mapping activation [EMSR847](https://mapping.emergency.copernicus.eu/activations/EMSR847/), Tropical Cyclone Melissa in the Caribbean (Storm, Haiti, Cuba, Jamaica): 471 features from 4 product package(s), AOI 01 Kingston, 02 Portmore, 03 Morant Bay, 04 Fairy Hills. Rows by `source_layer`: physiographyL (471). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR847. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR847] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr847-physiography.parquet` (GeoParquet), `emsr847-physiography.pmtiles` (tiles, layer `emsr847-physiography`), `styles/default.json`.

## Columns

21 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `elev`, `notation`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `physiographyL` (471) |
| `product_type` | `REF` (471) |
| `notation` | `Not Applicable` (471) |
| `obj_type` | `CA010-Elevation Contour` (471) |
| `or_src_name` | `FABDEM` (471) |

## Provenance

From the EMS Rapid Mapping API record of EMSR847 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR847_AOI01_REF_PRODUCT_v1.zip`: AOI 01, Reference, first product, version 1
- `EMSR847_AOI02_REF_PRODUCT_v1.zip`: AOI 02, Reference, first product, version 1
- `EMSR847_AOI03_REF_PRODUCT_v1.zip`: AOI 03, Reference, first product, version 1
- `EMSR847_AOI04_REF_PRODUCT_v1.zip`: AOI 04, Reference, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr847/emsr847-physiography/collection.json).
