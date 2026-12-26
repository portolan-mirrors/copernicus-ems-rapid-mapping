# EMSR780 Tropical Cyclone CHIDO in Mayotte, France: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR780](https://mapping.emergency.copernicus.eu/activations/EMSR780/), Tropical Cyclone CHIDO in Mayotte, France (Storm, France; event 2024-12-14, activated 2024-12-13): 50 features from 7 product package(s), AOI 02 Koungou, 03 Kaweni, 04 Mamoudzou, 05 La Vigie, 06 Majicavo-Koropa, 07 Bandrele, 08 Dembeni. Rows by `source_layer`: imageFootprintA (43), areaOfInterestA (7). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR780. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR780] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr780-analysis-extent.parquet` (GeoParquet), `emsr780-analysis-extent.pmtiles` (tiles, layer `emsr780-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (43), `areaOfInterestA` (7) |
| `product_type` | `GRA` (50) |
| `obj_type` | `Not Analysed` (24), `Image Footprint` (19), `<null>` (7) |
| `or_src_name` | `Pleiades-1A-1B` (25), `Pleiades Neo` (10), `<null>` (7), `GeoEye-1` (4) |

## Provenance

From the EMS Rapid Mapping API record of EMSR780 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr780/emsr780-analysis-extent/collection.json).
