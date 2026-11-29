# Every change in `45f8ce5`

This page lists every change between the published versions `d484004` (November 27, 2026) and `45f8ce5` (November 29, 2026): 16 changes, taken from the source history one by one, grouped by the part of the product they touch most. The summary is in the [release notes](Release-Notes).

## LexiOS (7)

- One own GPT writer and one own FAT32 and ext3 formatter, used for images and for disks (11/28)
- The installer partitions, formats, mounts and syncs without outside programs (11/28)
- The installer checks the signatures of the slot boot files and the integrity trees itself (11/28)
- An installed disk keeps its state on its own partition, the state fills the disk, and GPU firmware is in the slot boot files (11/28)
- The installer refuses a disk whose partition table header is missing, and reads tables on 4096-byte sectors (11/28)
- The image tool's partition helper prepared for dual boot; test fixtures carry slot boot files (11/28)
- Layout tests: slot boot files in the image fixture, typed size in the boot-partition sizing check (11/28)

## LexiEngine (2)

- Inkling 2: cache rows of 8, 6 and 5 bits beside 4 bits, and faster generation at long context (11/28)
- Flash-Next generates 1.26x to 1.45x faster: experts reach the card on eight threads, beside the drive (11/28)

## LexiPanel (4)

- The Storage tab shows the install card; the plan's wording matches the installer (11/28)
- Installers & USB in plain words (11/28)
- New instance asks for the context, the cache precision and whether to start (11/28)
- New instance says which cache precisions Inkling 2 stores (11/28)

## Documentation (3)

- The wiki copy in the source brought in line with the published wiki of 11/28 (11/28)
- The wiki copy in the source: the short release notes of `d484004` and the corrections of 11/28 (11/28)
- The wiki copy in the source: release notes of `d484004` as published (11/28)
