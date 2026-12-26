# EMSR848 Flood in central Viet Nam: hydrography

The hydrography layers (`hydrographyA`, `hydrographyL`) of the Copernicus EMS Rapid Mapping activation [EMSR848](https://mapping.emergency.copernicus.eu/activations/EMSR848/), Flood in central Viet Nam (Flood, Viet Nam): 858 features from 2 product package(s), AOI 05 West Hue, 06 East Hue. Rows by `source_layer`: hydrographyA (457), hydrographyL (401). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR848. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR848] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr848-hydrography.parquet` (GeoParquet), `emsr848-hydrography.pmtiles` (tiles, layer `emsr848-hydrography`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `simplified`, `name`, `notation`, `or_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `hydrographyA` (457), `hydrographyL` (401) |
| `product_type` | `REF` (858) |
| `notation` | `Not Applicable` (858) |
| `obj_type` | `BH141-Stream` (316), `BH140-River` (285), `BH130-Reservoir` (158), `BH080-Lake` (99) |
| `or_src_name` | `Open Street Map` (600), `SPOT-6-7` (258) |

## Provenance

From the EMS Rapid Mapping API record of EMSR848 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR848_AOI05_REF_PRODUCT_v1.zip`: AOI 05, Reference, first product, version 1
- `EMSR848_AOI06_REF_PRODUCT_v1.zip`: AOI 06, Reference, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr848/emsr848-hydrography/collection.json).
