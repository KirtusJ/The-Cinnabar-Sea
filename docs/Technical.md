# Engineering references

The Linux host is the native [Heliograph desktop gate](https://github.com/KirtusJ/Heliograph/tree/9f23e957115ab62ccad3d6a9b1d0d10e38eb2e33/desktop), paired with [Humboldt 0.6.0](https://github.com/KirtusJ/Humboldt/tree/32e42db79d6a222f8ee434e8cf417022855d6b6c). The [Canary renderer](https://github.com/KirtusJ/Heliograph/blob/9f23e957115ab62ccad3d6a9b1d0d10e38eb2e33/core/README.md) transforms signed positions and normals into a 16-subpixel projection with a shared depth buffer. The renderer binary and Linux binding command match the distribution build log. The studio control rendered a jade knot at yaw 128 in a 640 by 360 target before game work began.

Relevant offline formats and platform operations

- [Blender 4.5 Wavefront interchange](https://docs.blender.org/manual/en/4.5/files/import_export/obj.html) and [editing normals](https://docs.blender.org/manual/en/latest/modeling/meshes/editing/mesh/normals.html)
- [Mapping character codes](https://learn.microsoft.com/en-us/typography/opentype/otspec184/cmap), [glyph locations](https://learn.microsoft.com/en-gb/typography/opentype/spec/loca) and [outlines](https://learn.microsoft.com/en-us/typography/opentype/spec/glyf)
- [SDL2 logical viewport](https://wiki.libsdl.org/SDL2/SDL_RenderSetLogicalSize), [file operations](https://wiki.libsdl.org/SDL2/SDL_RWFromFile) and [write counts](https://wiki.libsdl.org/SDL2/SDL_RWwrite)
- [Debian 12 amd64 nocloud image and checksums](https://cloud.debian.org/images/cloud/bookworm/latest/) for a local QEMU guest, separate from the distributed program.
