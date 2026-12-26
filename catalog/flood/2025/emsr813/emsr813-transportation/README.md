# EMSR813 Flood in Ecuador: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR813](https://mapping.emergency.copernicus.eu/activations/EMSR813/), Flood in Ecuador (Flood, Ecuador; event 2025-07-03, activated 2025-07-08): 156 features from 1 product package(s), AOI 01 Cumbaratza. Rows by `damage_gra`: No visible damage (150), Not Analysed (2), Damaged (2), and 2 more values (2 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR813. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR813] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr813-transportation.parquet` (GeoParquet), `emsr813-transportation.pmtiles` (tiles, layer `emsr813-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (156) |
| `product_type` | `GRA` (156) |
| `notation` | `Not Applicable` (156) |
| `det_method` | `Photo-interpretation` (156) |
| `damage_gra` | `No visible damage` (150), `Not Analysed` (2), `Damaged` (2), `Possibly damaged` (1) |
| `obj_type` | `211-Highways, Streets and Roads` (151), `214-Bridges, Elevated Highways, Tunnels and Subways` (4), `213-Airfield` (1) |
| `info` | `21122-Local Road` (125), `21124-Cart Track` (11), `21120-Primary Road` (8), `2111-Highways` (7) |
| `dmg_src_name` | `Pleiades-1A-1B` (156) |
| `or_src_name` | `Open Street Map` (152), `WorldView-3` (4) |

## Provenance

From the EMS Rapid Mapping API record of EMSR813 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr813/emsr813-transportation/collection.json).
