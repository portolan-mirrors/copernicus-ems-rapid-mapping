# EMSR892 Wildfire in Andalusia, Spain: facilities

The facilities layers (`facilitiesL`, `facilitiesA`) of the Copernicus EMS Rapid Mapping activation [EMSR892](https://mapping.emergency.copernicus.eu/activations/EMSR892/), Wildfire in Andalusia, Spain (Wildfire, Spain; event 2026-07-09, activated 2026-07-10): 16 features from 1 product package(s), AOI 01 Los Gallardos. Rows by `damage_gra`: Possibly damaged (16). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR892. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR892] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr892-facilities.parquet` (GeoParquet), `emsr892-facilities.pmtiles` (tiles, layer `emsr892-facilities`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesL` (15), `facilitiesA` (1) |
| `product_type` | `GRA` (16) |
| `notation` | `Not Applicable` (16) |
| `det_method` | `Photo-interpretation` (16) |
| `damage_gra` | `Possibly damaged` (16) |
| `obj_type` | `22-Pipelines, Communication and Electricity Lines` (15), `23-Complex Constructions on Industrial Sites` (1) |
| `info` | `2214-Long-distance electricity lines` (15), `2301-Constructions for mining or extraction` (1) |
| `dmg_src_name` | `Legion` (16) |
| `or_src_name` | `Open Street Map` (16) |

## Provenance

From the EMS Rapid Mapping API record of EMSR892 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr892/emsr892-facilities/collection.json).
