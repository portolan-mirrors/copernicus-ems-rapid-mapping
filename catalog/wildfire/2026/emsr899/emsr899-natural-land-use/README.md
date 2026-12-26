# EMSR899 Wildfire in Saumos, France: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR899](https://mapping.emergency.copernicus.eu/activations/EMSR899/), Wildfire in Saumos, France (Wildfire, France): 88,022 features from 2 product package(s), AOI 01 Le Porge. Rows by `damage_gra`: Affected (88,022). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR899. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR899] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr899-natural-land-use.parquet` (GeoParquet), `emsr899-natural-land-use.pmtiles` (tiles, layer `emsr899-natural-land-use`), `styles/default.json`.

## Columns

32 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (88,022) |
| `product_type` | `GRA` (88,022) |
| `notation` | `Not Applicable` (88,022) |
| `det_method` | `Automatic extraction` (88,022) |
| `damage_gra` | `Affected` (88,022) |
| `obj_type` | `3-Forests and Semi-natural Areas` (81,778), `2-Agricultural Areas` (3,615), `998-Other` (2,404), `4-Wetlands` (225) |
| `info` | `312-Coniferous forest` (56,170), `324-Transitional woodland shrub` (22,735), `998-Other` (2,404), `313-Mixed forest` (1,864) |
| `dmg_src_name` | `Legion` (88,022) |
| `or_src_name` | `CLC` (88,022) |

## Provenance

From the EMS Rapid Mapping API record of EMSR899 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR899_AOI01_GRA_MONIT01_v2.zip`: AOI 01, Grading, monitoring 1, version 2
- `EMSR899_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr899/emsr899-natural-land-use/collection.json).
