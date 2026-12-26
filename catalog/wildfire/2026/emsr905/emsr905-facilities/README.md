# EMSR905 Wildfires in Plana Baixa, Spain: facilities

The facilities layers (`facilitiesL`, `facilitiesA`) of the Copernicus EMS Rapid Mapping activation [EMSR905](https://mapping.emergency.copernicus.eu/activations/EMSR905/), Wildfires in Plana Baixa, Spain (Wildfire, Spain; event 2026-07-25, activated 2026-07-26): 28 features from 1 product package(s), AOI 01 Artana. Rows by `damage_gra`: Possibly damaged (28). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR905. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR905] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr905-facilities.parquet` (GeoParquet), `emsr905-facilities.pmtiles` (tiles, layer `emsr905-facilities`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesL` (21), `facilitiesA` (7) |
| `product_type` | `GRA` (28) |
| `notation` | `Not Applicable` (28) |
| `det_method` | `Photo-interpretation` (21), `Not Applicable` (7) |
| `damage_gra` | `Possibly damaged` (28) |
| `obj_type` | `22-Pipelines, Communication and Electricity Lines` (21), `24-Other Civil Engineering Works` (4), `23-Complex Constructions on Industrial Sites` (3) |
| `info` | `2224-Local electricity and telecommunication cables` (16), `2214-Long-distance electricity lines` (4), `2301-Constructions for mining or extraction` (3), `2411-Sports grounds` (2) |
| `dmg_src_name` | `Legion` (28) |
| `or_src_name` | `Open Street Map` (28) |

## Provenance

From the EMS Rapid Mapping API record of EMSR905 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr905/emsr905-facilities/collection.json).
