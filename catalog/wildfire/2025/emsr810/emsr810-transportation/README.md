# EMSR810 Wildfire in Saxony, Germany: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR810](https://mapping.emergency.copernicus.eu/activations/EMSR810/), Wildfire in Saxony, Germany (Wildfire, Germany; event 2025-07-02, activated 2025-07-03): 1,173 features from 1 product package(s), AOI 01 Zeithain. Rows by `damage_gra`: No visible damage (1,105), Possibly damaged (68). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR810. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR810] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr810-transportation.parquet` (GeoParquet), `emsr810-transportation.pmtiles` (tiles, layer `emsr810-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (1,173) |
| `product_type` | `GRA` (1,173) |
| `notation` | `Not Applicable` (1,173) |
| `det_method` | `Photo-interpretation` (1,173) |
| `damage_gra` | `No visible damage` (1,105), `Possibly damaged` (68) |
| `obj_type` | `211-Highways, Streets and Roads` (1,044), `212-Railways` (129) |
| `info` | `21124-Cart Track` (555), `21122-Local Road` (404), `2121-Long-distance railways` (129), `21121-Secondary Road` (47) |
| `dmg_src_name` | `Pleiades-1A-1B` (1,173) |
| `or_src_name` | `Open Street Map` (1,173) |

## Provenance

From the EMS Rapid Mapping API record of EMSR810 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr810/emsr810-transportation/collection.json).
