# EMSR795 Flood in Italy: facilities

The facilities layers (`facilitiesL`, `facilitiesA`) of the Copernicus EMS Rapid Mapping activation [EMSR795](https://mapping.emergency.copernicus.eu/activations/EMSR795/), Flood in Italy (Flood, Italy; event 2025-03-14, activated 2025-03-14): 51 features from 1 product package(s), AOI 02 Sesto Fiorentino. Rows by `damage_gra`: Possibly damaged (45), Damaged (6). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR795. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR795] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr795-facilities.parquet` (GeoParquet), `emsr795-facilities.pmtiles` (tiles, layer `emsr795-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesL` (40), `facilitiesA` (11) |
| `product_type` | `GRA` (51) |
| `notation` | `Not Applicable` (51) |
| `det_method` | `Photo-interpretation` (51) |
| `damage_gra` | `Possibly damaged` (45), `Damaged` (6) |
| `obj_type` | `22-Pipelines, Communication and Electricity Lines` (40), `24-Other Civil Engineering Works` (8), `23-Complex Constructions on Industrial Sites` (3) |
| `info` | `2214-Long-distance electricity lines` (40), `2412-Other sport and recreation constructions` (7), `2302-Power plant constructions` (2), `2301-Constructions for mining or extraction` (1) |
| `dmg_src_name` | `Pleiades-1A-1B` (51) |
| `or_src_name` | `Open Street Map` (51) |

## Provenance

From the EMS Rapid Mapping API record of EMSR795 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr795/emsr795-facilities/collection.json).
