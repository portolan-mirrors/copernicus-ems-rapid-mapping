# EMSR730 Wildfire in Latas, Greece: facilities

The facilities layers (`facilitiesL`) of the Copernicus EMS Rapid Mapping activation [EMSR730](https://mapping.emergency.copernicus.eu/activations/EMSR730/), Wildfire in Latas, Greece (Wildfire, Greece; event 2024-06-21, activated 2024-06-22): 1 features from 1 product package(s), AOI 01 Latas. Rows by `damage_gra`: Possibly damaged (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR730. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR730] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr730-facilities.parquet` (GeoParquet), `emsr730-facilities.pmtiles` (tiles, layer `emsr730-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesL` (1) |
| `product_type` | `GRA` (1) |
| `notation` | `Not Applicable` (1) |
| `det_method` | `Photo-interpretation` (1) |
| `damage_gra` | `Possibly damaged` (1) |
| `obj_type` | `22-Pipelines, Communication and Electricity Lines` (1) |
| `info` | `2214-Long-distance electricity lines` (1) |
| `dmg_src_name` | `Pleiades-1A-1B` (1) |
| `or_src_name` | `Open Street Map` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR730 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr730/emsr730-facilities/collection.json).
