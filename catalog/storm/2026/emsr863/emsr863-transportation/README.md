# EMSR863 Tropical Cyclone FYTIA in  Madagascar: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR863](https://mapping.emergency.copernicus.eu/activations/EMSR863/), Tropical Cyclone FYTIA in  Madagascar (Storm, Madagascar): 255 features from 3 product package(s), AOI 02 Manakambahiny, 03 Amboditavolo, 20 Ambato Boeny. Rows by `damage_gra`: No visible damage (233), Possibly damaged (21), Damaged (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR863. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR863] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr863-transportation.parquet` (GeoParquet), `emsr863-transportation.pmtiles` (tiles, layer `emsr863-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (255) |
| `product_type` | `GRA` (255) |
| `notation` | `Not Applicable` (255) |
| `det_method` | `Photo-interpretation` (166), `Not Applicable` (89) |
| `damage_gra` | `No visible damage` (233), `Possibly damaged` (21), `Damaged` (1) |
| `obj_type` | `211-Highways, Streets and Roads` (254), `215-Harbours, waterways, dams and other waterworksÂ ` (ends with U+00A0) (1) |
| `info` | `21124-Cart Track` (164), `21122-Local Road` (80), `21120-Primary Road` (10), `21510-Harbours` (1) |
| `dmg_src_name` | `Legion` (166), `Not Applicable` (89) |
| `or_src_name` | `Open Street Map` (255) |

## Provenance

From the EMS Rapid Mapping API record of EMSR863 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR863_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR863_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR863_AOI20_GRA_PRODUCT_v1.zip`: AOI 20, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr863/emsr863-transportation/collection.json).
