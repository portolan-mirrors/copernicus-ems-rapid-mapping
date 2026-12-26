# EMSR795 Flood in Italy: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR795](https://mapping.emergency.copernicus.eu/activations/EMSR795/), Flood in Italy (Flood, Italy; event 2025-03-14, activated 2025-03-14): 6,644 features from 1 product package(s), AOI 02 Sesto Fiorentino. Rows by `damage_gra`: No visible damage (6,626), Possibly damaged (12), Damaged (5), and 1 more value (1 row). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR795. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR795] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr795-transportation.parquet` (GeoParquet), `emsr795-transportation.pmtiles` (tiles, layer `emsr795-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (6,644) |
| `product_type` | `GRA` (6,644) |
| `notation` | `Not Applicable` (6,644) |
| `det_method` | `Photo-interpretation` (6,644) |
| `damage_gra` | `No visible damage` (6,626), `Possibly damaged` (12), `Damaged` (5), `Destroyed` (1) |
| `obj_type` | `211-Highways, Streets and Roads` (6,403), `212-Railways` (241) |
| `info` | `21122-Local Road` (3,560), `21124-Cart Track` (1,620), `21121-Secondary Road` (525), `21120-Primary Road` (450) |
| `dmg_src_name` | `Pleiades-1A-1B` (6,644) |
| `or_src_name` | `Open Street Map` (6,644) |

## Provenance

From the EMS Rapid Mapping API record of EMSR795 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr795/emsr795-transportation/collection.json).
