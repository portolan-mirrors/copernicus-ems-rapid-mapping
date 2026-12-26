# EMSR810 Wildfire in Saxony, Germany: facilities

The facilities layers (`facilitiesA`) of the Copernicus EMS Rapid Mapping activation [EMSR810](https://mapping.emergency.copernicus.eu/activations/EMSR810/), Wildfire in Saxony, Germany (Wildfire, Germany; event 2025-07-02, activated 2025-07-03): 1 features from 1 product package(s), AOI 01 Zeithain. Rows by `damage_gra`: Possibly damaged (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR810. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR810] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr810-facilities.parquet` (GeoParquet), `emsr810-facilities.pmtiles` (tiles, layer `emsr810-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesA` (1) |
| `product_type` | `GRA` (1) |
| `notation` | `Not Applicable` (1) |
| `det_method` | `Photo-interpretation` (1) |
| `damage_gra` | `Possibly damaged` (1) |
| `obj_type` | `24-Other Civil Engineering Works` (1) |
| `info` | `2420-Dump site` (1) |
| `dmg_src_name` | `Pleiades-1A-1B` (1) |
| `or_src_name` | `Open Street Map` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR810 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr810/emsr810-facilities/collection.json).
