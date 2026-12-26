# EMSR851 Flood in  Sri Lanka: facilities

The facilities layers (`facilitiesA`, `facilitiesL`) of the Copernicus EMS Rapid Mapping activation [EMSR851](https://mapping.emergency.copernicus.eu/activations/EMSR851/), Flood in  Sri Lanka (Flood, Sri Lanka): 7 features from 2 product package(s), AOI 07 Malwana, 09 Gampola. Rows by `damage_gra`: Possibly damaged (7). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR851. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR851] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr851-facilities.parquet` (GeoParquet), `emsr851-facilities.pmtiles` (tiles, layer `emsr851-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesA` (6), `facilitiesL` (1) |
| `product_type` | `GRA` (7) |
| `notation` | `Not Applicable` (7) |
| `det_method` | `Photo-interpretation` (7) |
| `damage_gra` | `Possibly damaged` (7) |
| `obj_type` | `23-Complex Constructions on Industrial Sites` (6), `22-Pipelines, Communication and Electricity Lines` (1) |
| `info` | `2301-Constructions for mining or extraction` (6), `2214-Long-distance electricity lines` (1) |
| `dmg_src_name` | `GeoEye-1` (6), `GeoEye` (1) |
| `or_src_name` | `Open Street Map` (7) |

## Provenance

From the EMS Rapid Mapping API record of EMSR851 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR851_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1
- `EMSR851_AOI09_GRA_PRODUCT_v1.zip`: AOI 09, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr851/emsr851-facilities/collection.json).
