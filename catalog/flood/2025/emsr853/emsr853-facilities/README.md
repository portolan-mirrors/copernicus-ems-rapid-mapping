# EMSR853 Flood in  Bolivia: facilities

The facilities layers (`facilitiesA`) of the Copernicus EMS Rapid Mapping activation [EMSR853](https://mapping.emergency.copernicus.eu/activations/EMSR853/), Flood in  Bolivia (Flood, Bolivia): 3 features from 2 product package(s), AOI 04 El Torno, 06 Montero. Rows by `damage_gra`: Possibly damaged (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR853. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR853] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr853-facilities.parquet` (GeoParquet), `emsr853-facilities.pmtiles` (tiles, layer `emsr853-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesA` (3) |
| `product_type` | `GRA` (3) |
| `notation` | `Not Applicable` (3) |
| `det_method` | `Photo-interpretation` (3) |
| `damage_gra` | `Possibly damaged` (3) |
| `obj_type` | `24-Other Civil Engineering Works` (3) |
| `info` | `2412-Other sport and recreation constructions` (2), `241-Sport and recreation constructions` (1) |
| `dmg_src_name` | `WorldView-3` (2), `Legion` (1) |
| `or_src_name` | `Open Street Map` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR853 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR853_AOI04_GRA_MONIT01_v1.zip`: AOI 04, Grading, monitoring 1, version 1
- `EMSR853_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr853/emsr853-facilities/collection.json).
