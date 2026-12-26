# EMSR771 Flood in Emilia- Romagna, Italy: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR771](https://mapping.emergency.copernicus.eu/activations/EMSR771/), Flood in Emilia- Romagna, Italy (Flood, Italy; event 2024-10-20, activated 2024-10-20): 57 features from 15 product package(s), AOI 01 Budrio-Molinella, 04 Idice, 05 Cento, 06 Reggio Emilia, 07 Modena, 08 Colorno. Rows by `source_layer`: imageFootprintA (42), areaOfInterestA (15). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR771. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR771] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr771-analysis-extent.parquet` (GeoParquet), `emsr771-analysis-extent.pmtiles` (tiles, layer `emsr771-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (42), `areaOfInterestA` (15) |
| `product_type` | `DEL` (57) |
| `obj_type` | `Image Footprint` (33), `<null>` (15), `Not Analysed - No data` (9) |
| `or_src_name` | `Sentinel-2` (15), `<null>` (15), `COSMO-SkyMed` (10), `Sentinel-1` (7) |

## Provenance

From the EMS Rapid Mapping API record of EMSR771 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr771/emsr771-analysis-extent/collection.json).
