# EMSR848 Flood in central Viet Nam: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR848](https://mapping.emergency.copernicus.eu/activations/EMSR848/), Flood in central Viet Nam (Flood, Viet Nam; event 2025-10-29, activated 2025-10-30): 1,337 features from 41 product package(s), AOI 01 Quang Ngai, 02 Tam Ky, 03 Da Nang, 04 Hue, 05 West Hue, 06 East Hue, 07 Xu Hue, 08 Ap Phù Le, 09 Huong So, 10 Phu Ngan, 11 Quang Thai, 12 Duong No, 13 Thuy Luong, 14 Loc An, 15 Vinh Phu, 16 Quy Nhon, 17 Tuy Hoa, 18 Nha Trang, 19 Kim Chau. Rows by `source_layer`: notAnalysedA (1,138), imageFootprintA (158), areaOfInterestA (41). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR848. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR848] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr848-analysis-extent.parquet` (GeoParquet), `emsr848-analysis-extent.pmtiles` (tiles, layer `emsr848-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (1,138), `imageFootprintA` (158), `areaOfInterestA` (41) |
| `product_type` | `DEL` (1,022), `GRA` (233), `REF` (82) |
| `obj_type` | `Not Analysed` (1,138), `Image Footprint` (90), `Not Analysed - No data` (68), `<null>` (41) |
| `or_src_name` | `GeoEye-1` (951), `Legion` (174), `SPOT-6-7` (93), `<null>` (41) |

## Provenance

From the EMS Rapid Mapping API record of EMSR848 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr848/emsr848-analysis-extent/collection.json).
