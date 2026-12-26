# EMSR922 Wildfire in Montenegro and Bosnia and Herzegovina: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR922](https://mapping.emergency.copernicus.eu/activations/EMSR922/), Wildfire in Montenegro and Bosnia and Herzegovina (Wildfire, Bosnia and Herzegovina, Montenegro; event 2026-08-14, activated 2026-08-15): 21,401 features from 64 product package(s), AOI 01 Strasevina, 02 Gjerana, 03 Maganik i Velje duboko, 04 Klopot Momce i Krzanja, 05 Krstac. Rows by `source_layer`: notAnalysedA (21,198), imageFootprintA (140), areaOfInterestA (63). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR922. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR922] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr922-analysis-extent.parquet` (GeoParquet), `emsr922-analysis-extent.pmtiles` (tiles, layer `emsr922-analysis-extent`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (21,198), `imageFootprintA` (140), `areaOfInterestA` (63) |
| `product_type` | `DEL` (21,221), `FEP` (171), `GRA` (9) |
| `obj_type` | `Not Analysed` (21,198), `Image Footprint` (129), `<null>` (63), `Not Analysed - No data` (11) |
| `or_src_name` | `Legion` (14,517), `WorldView-3` (4,526), `<null>` (1,317), `Sentinel-2` (587) |

## Provenance

From the EMS Rapid Mapping API record of EMSR922 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr922/emsr922-analysis-extent/collection.json).
