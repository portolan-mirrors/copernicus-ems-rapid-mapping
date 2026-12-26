# EMSR852 Wildfire in New Caledonia: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR852](https://mapping.emergency.copernicus.eu/activations/EMSR852/), Wildfire in New Caledonia (Wildfire, France, New Caledonia; event 2025-11-30, activated 2025-12-07): 251 features from 1 product package(s), AOI 01 Isle of Pines. Rows by `damage_gra`: No visible damage (249), Possibly damaged (2). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR852. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR852] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr852-transportation.parquet` (GeoParquet), `emsr852-transportation.pmtiles` (tiles, layer `emsr852-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (251) |
| `product_type` | `GRA` (251) |
| `notation` | `Not Applicable` (251) |
| `det_method` | `Photo-interpretation` (251) |
| `damage_gra` | `No visible damage` (249), `Possibly damaged` (2) |
| `obj_type` | `211-Highways, Streets and Roads` (249), `213-Airfield` (2) |
| `info` | `21124-Cart Track` (162), `21122-Local Road` (54), `21120-Primary Road` (33), `2130-Airfield runways` (2) |
| `dmg_src_name` | `Legion` (251) |
| `or_src_name` | `Open Street Map` (251) |

## Provenance

From the EMS Rapid Mapping API record of EMSR852 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr852/emsr852-transportation/collection.json).
