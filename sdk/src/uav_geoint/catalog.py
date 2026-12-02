
from pathlib import Path
import pystac


def list_assets(catalog_path):
    path = Path(catalog_path).expanduser().absolute()

    if not path.is_file():
        raise FileNotFoundError(path)

    catalog = pystac.Catalog.from_file(str(path))
    rows = []

    for item in catalog.get_all_items():
        for key, asset in sorted(item.assets.items()):

            href = asset.get_absolute_href()

            if href is None:
                raise ValueError(
                    f"Unresolved asset: {item.id}/{key}"
                )

            rows.append({
                "experiment": item.id,
                "key": key,
                "href": href
            })

    return sorted(
        rows,
        key=lambda r: (r["experiment"], r["key"])
    )
