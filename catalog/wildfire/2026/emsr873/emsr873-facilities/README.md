# EMSR873 Wildfire in Tuscany, Italy: facilities

The facilities layers (`facilitiesL`) of the Copernicus EMS Rapid Mapping activation [EMSR873](https://mapping.emergency.copernicus.eu/activations/EMSR873/), Wildfire in Tuscany, Italy (Wildfire, Italy; event 2026-04-28, activated 2026-05-01): 65 features from 1 product package(s), AOI 01 Pisa. Rows by `damage_gra`: Possibly damaged (65). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR873. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR873] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr873-facilities.parquet` (GeoParquet), `emsr873-facilities.pmtiles` (tiles, layer `emsr873-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesL` (65) |
| `product_type` | `GRA` (65) |
| `notation` | `Not Applicable` (65) |
| `det_method` | `Photo-interpretation` (65) |
| `damage_gra` | `Possibly damaged` (65) |
| `obj_type` | `22-Pipelines, Communication and Electricity Lines` (65) |
| `info` | `2214-Long-distance electricity lines` (50), `2224-Local electricity and telecommunication cables` (15) |
| `dmg_src_name` | `SPOT-6-7` (65) |
| `or_src_name` | `Open Street Map` (65) |

## Provenance

From the EMS Rapid Mapping API record of EMSR873 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr873/emsr873-facilities/collection.json).
