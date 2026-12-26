# EMSR712 Flood in Lower Saxony region, Germany: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR712](https://mapping.emergency.copernicus.eu/activations/EMSR712/), Flood in Lower Saxony region, Germany (Flood, Germany; event 2023-12-24, activated 2023-12-22): 254 features from 71 product package(s), AOI 01 Hase River, 02 Hunte River, 03 Weser River North, 04 Weser River South, 05 Aller River, 06 Leine-Rhume Rivers, 07 Innerste River, 08 Fuhse River, 09 Oker-Schunter Rivers, 10 Berga. Rows by `source_layer`: imageFootprintA (183), areaOfInterestA (71). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR712. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR712] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr712-analysis-extent.parquet` (GeoParquet), `emsr712-analysis-extent.pmtiles` (tiles, layer `emsr712-analysis-extent`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `Area_km2`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`. EMS publishes no meaning for `Area_km2`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (183), `areaOfInterestA` (71) |
| `product_type` | `DEL` (254) |
| `obj_type` | `Image Footprint` (143), `<null>` (71), `Not Analysed - No data` (39), `Not Analysed` (1) |
| `or_src_name` | `<null>` (71), `Sentinel-2` (70), `Sentinel-1` (41), `COSMO-SkyMed` (36) |

## Provenance

From the EMS Rapid Mapping API record of EMSR712 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr712/emsr712-analysis-extent/collection.json).
