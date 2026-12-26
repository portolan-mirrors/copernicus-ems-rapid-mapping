# EMSR924 Wildfire in Friuli, Italy: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR924](https://mapping.emergency.copernicus.eu/activations/EMSR924/), Wildfire in Friuli, Italy (Wildfire, Italy; event 2026-08-13, activated 2026-08-16): 3,324 features from 1 product package(s), AOI 01 Tolmezzo. Rows by `damage_gra`: No visible damage (3,324). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR924. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR924] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr924-transportation.parquet` (GeoParquet), `emsr924-transportation.pmtiles` (tiles, layer `emsr924-transportation`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (3,324) |
| `product_type` | `GRA` (3,324) |
| `notation` | `Not Applicable` (3,324) |
| `det_method` | `Not Applicable` (3,324) |
| `damage_gra` | `No visible damage` (3,324) |
| `obj_type` | `211-Highways, Streets and Roads` (3,295), `212-Railways` (29) |
| `info` | `21122-Local Road` (1,562), `21124-Cart Track` (1,279), `21120-Primary Road` (182), `2111-Highways` (148) |
| `dmg_src_name` | `Legion` (3,324) |
| `or_src_name` | `Open Street Map` (3,324) |

## Provenance

From the EMS Rapid Mapping API record of EMSR924 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr924/emsr924-transportation/collection.json).
