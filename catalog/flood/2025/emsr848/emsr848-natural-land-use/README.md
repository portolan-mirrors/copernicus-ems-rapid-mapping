# EMSR848 Flood in central Viet Nam: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR848](https://mapping.emergency.copernicus.eu/activations/EMSR848/), Flood in central Viet Nam (Flood, Viet Nam): 12,254 features from 2 product package(s), AOI 05 West Hue, 06 East Hue. Rows by `source_layer`: naturalLandUseA (12,254). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR848. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR848] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr848-natural-land-use.parquet` (GeoParquet), `emsr848-natural-land-use.pmtiles` (tiles, layer `emsr848-natural-land-use`), `styles/default.json`.

## Columns

29 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (12,254) |
| `product_type` | `REF` (12,254) |
| `notation` | `Not Applicable` (12,254) |
| `det_method` | `Not Applicable` (12,254) |
| `obj_type` | `3-Forests and Semi-natural Areas` (7,543), `2-Agricultural Areas` (2,049), `998-Other` (1,551), `4-Wetlands` (1,111) |
| `info` | `31-Forests` (4,514), `24-Heterogeneous agricultural areas` (2,049), `998-Other` (1,551), `311-Broad-leaved forest` (1,394) |
| `dmg_src_name` | `Not Applicable` (12,254) |
| `or_src_name` | `Copernicus Global Land Cover` (12,254) |

## Provenance

From the EMS Rapid Mapping API record of EMSR848 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR848_AOI05_REF_PRODUCT_v1.zip`: AOI 05, Reference, first product, version 1
- `EMSR848_AOI06_REF_PRODUCT_v1.zip`: AOI 06, Reference, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr848/emsr848-natural-land-use/collection.json).
