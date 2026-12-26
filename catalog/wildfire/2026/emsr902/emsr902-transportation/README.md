# EMSR902 Wildfire in Biscarrosse, France: transportation

The transportation layers (`transportationL`, `transportationA`) of the Copernicus EMS Rapid Mapping activation [EMSR902](https://mapping.emergency.copernicus.eu/activations/EMSR902/), Wildfire in Biscarrosse, France (Wildfire, France; event 2026-07-23, activated 2026-07-24): 2,147 features from 1 product package(s), AOI 01 Biscarrosse. Rows by `damage_gra`: No visible damage (2,146), Possibly damaged (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR902. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR902] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr902-transportation.parquet` (GeoParquet), `emsr902-transportation.pmtiles` (tiles, layer `emsr902-transportation`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (2,146), `transportationA` (1) |
| `product_type` | `GRA` (2,147) |
| `notation` | `Not Applicable` (2,147) |
| `det_method` | `Photo-interpretation` (2,147) |
| `damage_gra` | `No visible damage` (2,146), `Possibly damaged` (1) |
| `obj_type` | `211-Highways, Streets and Roads` (2,113), `213-Airfield` (33), `215-Harbours, waterways, dams and other waterworks ` (ends with U+00A0) (1) |
| `info` | `21122-Local Road` (1,179), `21124-Cart Track` (741), `21121-Secondary Road` (189), `2130-Airfield runways` (33) |
| `dmg_src_name` | `Legion` (2,147) |
| `or_src_name` | `Open Street Map` (2,147) |

## Provenance

From the EMS Rapid Mapping API record of EMSR902 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr902/emsr902-transportation/collection.json).
