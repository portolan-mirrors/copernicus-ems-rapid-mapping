# EMSR850 Flood in  Albania: transportation

The transportation layers (`transportationL`, `transportationA`) of the Copernicus EMS Rapid Mapping activation [EMSR850](https://mapping.emergency.copernicus.eu/activations/EMSR850/), Flood in  Albania (Flood, Albania): 2,166 features from 2 product package(s), AOI 03 Mamurras, 05 Novosele. Rows by `damage_gra`: No visible damage (2,127), Possibly damaged (38), Damaged (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR850. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR850] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr850-transportation.parquet` (GeoParquet), `emsr850-transportation.pmtiles` (tiles, layer `emsr850-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (2,165), `transportationA` (1) |
| `product_type` | `GRA` (2,166) |
| `notation` | `Not Applicable` (2,166) |
| `det_method` | `Photo-interpretation` (1,630), `Not Applicable` (536) |
| `damage_gra` | `No visible damage` (2,127), `Possibly damaged` (38), `Damaged` (1) |
| `obj_type` | `211-Highways, Streets and Roads` (2,142), `212-Railways` (23), `213-Airfield` (1) |
| `info` | `21122-Local Road` (1,742), `21124-Cart Track` (225), `2111-Highways` (127), `21120-Primary Road` (37) |
| `dmg_src_name` | `PlanetScope` (2,166) |
| `or_src_name` | `Open Street Map` (2,165), `CLC` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR850 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR850_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR850_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr850/emsr850-transportation/collection.json).
