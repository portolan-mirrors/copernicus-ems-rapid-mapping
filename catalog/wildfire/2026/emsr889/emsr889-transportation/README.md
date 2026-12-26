# EMSR889 Wildfire in Pyrenees Regional Park, France: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR889](https://mapping.emergency.copernicus.eu/activations/EMSR889/), Wildfire in Pyrenees Regional Park, France (Wildfire, France; event 2026-07-05, activated 2026-07-07): 4,905 features from 1 product package(s), AOI 01 Trevillach. Rows by `damage_gra`: No visible damage (4,905). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR889. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR889] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr889-transportation.parquet` (GeoParquet), `emsr889-transportation.pmtiles` (tiles, layer `emsr889-transportation`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (4,905) |
| `product_type` | `GRA` (4,905) |
| `notation` | `Not Applicable` (4,905) |
| `det_method` | `Photo-interpretation` (4,905) |
| `damage_gra` | `No visible damage` (4,905) |
| `obj_type` | `211-Highways, Streets and Roads` (4,877), `212-Railways` (27), `213-Airfield` (1) |
| `info` | `21124-Cart Track` (2,506), `21122-Local Road` (1,987), `21120-Primary Road` (235), `21121-Secondary Road` (136) |
| `dmg_src_name` | `Legion` (4,905) |
| `or_src_name` | `Open Street Map` (4,905) |

## Provenance

From the EMS Rapid Mapping API record of EMSR889 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr889/emsr889-transportation/collection.json).
