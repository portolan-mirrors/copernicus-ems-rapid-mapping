# EMSR765 Wildfire in Bolivia: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR765](https://mapping.emergency.copernicus.eu/activations/EMSR765/), Wildfire in Bolivia (Wildfire, Bolivia; event 2024-08-04, activated 2024-09-23): 17,437 features from 40 product package(s), AOI 01 El Macho, 02 El Presto, 03 El Peleador, 04 La Madre, 05 Perro Cansado, 06 Puente de San Pablo, 07 Baures, 08 El Carmen, 09 Loreto, 10 Ascensión de Guarayos, 11 Los Limos, 12 Masicuri, 13 San Matias, 14 San Rafael. Rows by `source_layer`: imageFootprintA (17,397), areaOfInterestA (40). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR765. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR765] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr765-analysis-extent.parquet` (GeoParquet), `emsr765-analysis-extent.pmtiles` (tiles, layer `emsr765-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (17,397), `areaOfInterestA` (40) |
| `product_type` | `DEL` (17,437) |
| `obj_type` | `Not Analysed` (17,301), `Image Footprint` (83), `<null>` (40), `Not Analysed - No data` (13) |
| `or_src_name` | `Sentinel-2` (14,070), `Landsat-8` (3,307), `<null>` (40), `SPOT-6-7` (19) |

## Provenance

From the EMS Rapid Mapping API record of EMSR765 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr765/emsr765-analysis-extent/collection.json).
