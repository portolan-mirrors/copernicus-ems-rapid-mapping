# EMSR812 Wildfire in Pauls, Spain: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR812](https://mapping.emergency.copernicus.eu/activations/EMSR812/), Wildfire in Pauls, Spain (Wildfire, Spain; event 2025-07-07, activated 2025-07-08): 2,676 features from 1 product package(s), AOI 01 Pauls. Rows by `damage_gra`: No visible damage (2,660), Possibly damaged (12), Damaged (4). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR812. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR812] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr812-transportation.parquet` (GeoParquet), `emsr812-transportation.pmtiles` (tiles, layer `emsr812-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (2,676) |
| `product_type` | `GRA` (2,676) |
| `notation` | `Not Applicable` (2,676) |
| `det_method` | `Photo-interpretation` (2,676) |
| `damage_gra` | `No visible damage` (2,660), `Possibly damaged` (12), `Damaged` (4) |
| `obj_type` | `211-Highways, Streets and Roads` (2,675), `212-Railways` (1) |
| `info` | `21124-Cart Track` (1,452), `21122-Local Road` (1,013), `21120-Primary Road` (181), `21121-Secondary Road` (29) |
| `dmg_src_name` | `Pleiades-1A-1B` (2,676) |
| `or_src_name` | `Open Street Map` (2,676) |

## Provenance

From the EMS Rapid Mapping API record of EMSR812 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr812/emsr812-transportation/collection.json).
