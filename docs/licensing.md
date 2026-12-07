# Licensing

## Scope

Apache License 2.0 applies only to files under `examples/` marked
`SPDX-License-Identifier: Apache-2.0`. The full text is in
`LICENSES/Apache-2.0.txt`. This grant permits use, modification, and
redistribution of those marked examples subject to the license terms,
including retention of notices and marking changed files.

No license is granted here for the commercial product, its executable,
branding, or other material. Those rights remain reserved by their respective
owners. Apache 2.0 does not grant trademark rights.

## Ownership and contributions

The project owner states that the source project is theirs. This statement has
not independently verified employment, client, commission, third-party,
asset, or earlier contributor rights. The current contribution agreement is a
draft, not a legally reviewed or adopted agreement. Do not accept outside
contributions until counsel reviews the draft and the owner establishes a
signature and record-retention process.

The proposed policy is that accepted contributions be assigned to the project
owner while the owner grants the required rights to distribute them under the
applicable file license. This is intended to preserve centralized ownership;
it does not mean a contribution transfers automatically merely by submitting a
pull request.

## Third-party packages in the source project

The source `requirements.txt` pins Pillow 10.0.0 and PyInstaller 6.1.0.
Pillow is referenced only by the source verification script, not by the
application modules inspected. PyInstaller is used for packaging. Their
licenses are identified by their upstream materials: Pillow 10.0.0 is
MIT-CMU; PyInstaller 6.1.0 describes its GPL licensing and commercial-use
exception. This does not establish which components are bundled in the
existing installer or clear redistribution of that binary.

The portfolio examples have no external Python package dependencies.

