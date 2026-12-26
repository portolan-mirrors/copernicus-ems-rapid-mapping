# EMSR861 Storm Kristin and Flooding in Central Portugal, Galicia and Andalusia, Spain: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `modelledEventA`, `observedEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR861](https://mapping.emergency.copernicus.eu/activations/EMSR861/), Storm Kristin and Flooding in Central Portugal, Galicia and Andalusia, Spain (Flood, Spain, Portugal; event 2026-01-28, activated 2026-01-28): 409,696 features from 56 product package(s), AOI 01 Cordoba, 02 Granada, 03 Mengibar, 04 Villacarrillo, 05 Coimbra, 07 Xinzo de Limia, 12 Jerez de la Frontera, 13 La Linea de la Concepcion, 14 Sevilla, 15 Marchena, 17 Badajoz, 18 Don Benito, 19 Piedrabuena, 20 Areeiras de Limia, 22 Cartajima, 23 Grazalema, 24 Jimera de Libar, 25 Alcala del Valle, 26 Coria, 27 Rio Tietar, 28 Huelva, 29 San Juan de Puerto, 30 Facinas, 31 Antequera, 32 Cadiz, 33 Benalup Casas Viejas. Rows by `source_layer`: floodDepthA (248,856), modelledEventA (68,144), observedEventA (47,744), and 1 more value (44,952 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR861. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR861] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr861-observed-event.parquet` (GeoParquet), `emsr861-observed-event.pmtiles` (tiles, layer `emsr861-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (248,856), `modelledEventA` (68,144), `observedEventA` (47,744), `maximumFloodExtentA` (44,952) |
| `product_type` | `DEL` (408,664), `FEP` (674), `GRA` (358) |
| `event_type` | `<null>` (248,856), `5-Flood` (150,934), `5` (9,692), `6-Mass Movement` (214) |
| `obj_desc` | `Estimated Flood Depth` (257,145), `Riverine flood` (142,372), `51` (9,692), `Flash flood` (273) |
| `notation` | `<null>` (248,856), `Flooded area` (115,529), `Maximum flood extent` (35,260), `507` (9,692) |
| `det_method` | `Modelling` (349,893), `Semi-automatic extraction` (47,386), `4` (9,692), `Photo-interpretation` (2,725) |
| `dmg_src_name` | `Not Applicable` (361,952), `COSMO-SkyMed` (16,427), `Sentinel-1` (14,265), `COSMO-SkyMed Second Generation` (9,383) |
| `value` | `<null>` (160,840), `Below 0.50` (110,022), `0.50 to 1.00` (51,755), `1.00 to 2.00` (36,038) |

## Provenance

From the EMS Rapid Mapping API record of EMSR861 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr861/emsr861-observed-event/collection.json).
