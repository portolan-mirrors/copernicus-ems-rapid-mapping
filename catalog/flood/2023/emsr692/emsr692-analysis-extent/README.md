# EMSR692 Flood in Greece: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR692](https://mapping.emergency.copernicus.eu/activations/EMSR692/), Flood in Greece (Flood, Greece; event 2023-09-05, activated 2023-09-05): 1,413 features from 28 product package(s), AOI 01 Magnesia, 02 Palamas, 03 Larissa, 04 Stefanovikio, 05 Karditsa, 06 Keramidi, 07 Kalamaki. Rows by `source_layer`: imageFootprintA (1,385), areaOfInterestA (28). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR692. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR692] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr692-analysis-extent.parquet` (GeoParquet), `emsr692-analysis-extent.pmtiles` (tiles, layer `emsr692-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (1,385), `areaOfInterestA` (28) |
| `product_type` | `DEL` (1,413) |
| `obj_type` | `Not Analysed` (1,309), `Image Footprint` (58), `<null>` (28), `Not Analysed - No data` (18) |
| `or_src_name` | `WorldView-2` (478), `WorldView-3` (443), `SPOT-6-7` (245), `GeoEye-1` (176) |

## Provenance

From the EMS Rapid Mapping API record of EMSR692 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr692/emsr692-analysis-extent/collection.json).
