# EMSR838 Flood in Pakistan: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR838](https://mapping.emergency.copernicus.eu/activations/EMSR838/), Flood in Pakistan (Flood, Pakistan): 696 features from 2 product package(s), AOI 10 Daggar, 11 Wakeel Abad. Rows by `damage_gra`: No visible damage (448), Not Analysed (133), Possibly damaged (115). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR838. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR838] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr838-transportation.parquet` (GeoParquet), `emsr838-transportation.pmtiles` (tiles, layer `emsr838-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (696) |
| `product_type` | `GRA` (696) |
| `notation` | `Not Applicable` (696) |
| `det_method` | `Photo-interpretation` (573), `Not Applicable` (123) |
| `damage_gra` | `No visible damage` (448), `Not Analysed` (133), `Possibly damaged` (115) |
| `obj_type` | `211-Highways, Streets and Roads` (696) |
| `info` | `21122-Local Road` (463), `21124-Cart Track` (142), `21121-Secondary Road` (87), `21120-Primary Road` (4) |
| `dmg_src_name` | `Pleiades Neo` (696) |
| `or_src_name` | `Open Street Map` (539), `Pleiades Neo` (157) |

## Provenance

From the EMS Rapid Mapping API record of EMSR838 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR838_AOI10_GRA_PRODUCT_v1.zip`: AOI 10, Grading, first product, version 1
- `EMSR838_AOI11_GRA_PRODUCT_v1.zip`: AOI 11, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr838/emsr838-transportation/collection.json).
