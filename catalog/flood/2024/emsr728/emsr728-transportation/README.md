# EMSR728 Flood in Germany: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR728](https://mapping.emergency.copernicus.eu/activations/EMSR728/), Flood in Germany (Flood, Germany; event 2024-05-31, activated 2024-05-30): 135 features from 1 product package(s), AOI 09 Bogen. Rows by `damage_gra`: Possibly damaged (132), 966 (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR728. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR728] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr728-transportation.parquet` (GeoParquet), `emsr728-transportation.pmtiles` (tiles, layer `emsr728-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (135) |
| `product_type` | `GRA` (135) |
| `notation` | `Not Applicable` (135) |
| `det_method` | `Not Applicable` (68), `Photo-interpretation` (67) |
| `damage_gra` | `Possibly damaged` (132), `966` (3) |
| `obj_type` | `211-Highways, Streets and Roads` (135) |
| `info` | `21124-Cart Track` (96), `21123-No Driveway` (32), `21122-Local Road` (5), `21121-Secondary Road` (1) |
| `dmg_src_name` | `Pleiades-1A-1B` (135) |
| `or_src_name` | `Open Street Map` (135) |

## Provenance

From the EMS Rapid Mapping API record of EMSR728 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr728/emsr728-transportation/collection.json).
