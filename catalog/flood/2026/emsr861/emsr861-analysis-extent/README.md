# EMSR861 Storm Kristin and Flooding in Central Portugal, Galicia and Andalusia, Spain: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`, `notAnalysedA`) of the Copernicus EMS Rapid Mapping activation [EMSR861](https://mapping.emergency.copernicus.eu/activations/EMSR861/), Storm Kristin and Flooding in Central Portugal, Galicia and Andalusia, Spain (Flood, Spain, Portugal; event 2026-01-28, activated 2026-01-28): 193 features from 56 product package(s), AOI 01 Cordoba, 02 Granada, 03 Mengibar, 04 Villacarrillo, 05 Coimbra, 07 Xinzo de Limia, 12 Jerez de la Frontera, 13 La Linea de la Concepcion, 14 Sevilla, 15 Marchena, 17 Badajoz, 18 Don Benito, 19 Piedrabuena, 20 Areeiras de Limia, 22 Cartajima, 23 Grazalema, 24 Jimera de Libar, 25 Alcala del Valle, 26 Coria, 27 Rio Tietar, 28 Huelva, 29 San Juan de Puerto, 30 Facinas, 31 Antequera, 32 Cadiz, 33 Benalup Casas Viejas. Rows by `source_layer`: imageFootprintA (131), areaOfInterestA (56), notAnalysedA (6). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR861. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR861] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr861-analysis-extent.parquet` (GeoParquet), `emsr861-analysis-extent.pmtiles` (tiles, layer `emsr861-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (131), `areaOfInterestA` (56), `notAnalysedA` (6) |
| `product_type` | `DEL` (170), `GRA` (19), `FEP` (4) |
| `obj_type` | `Image Footprint` (110), `<null>` (56), `Not Analysed - No data` (21), `Not Analysed` (6) |
| `or_src_name` | `<null>` (56), `Sentinel-2` (43), `Sentinel-1` (41), `ICEYE` (10) |

## Provenance

From the EMS Rapid Mapping API record of EMSR861 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr861/emsr861-analysis-extent/collection.json).
