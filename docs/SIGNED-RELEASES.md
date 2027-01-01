# Signed releases — manifest and signature format v1

Status, honestly: the signing/verify tool exists in this repository
(`tools/release-signing/`, pure Blood on the `std.crypto` Ed25519
primitive) and is **IN_QC** on `hardening/qc-pass`. **No Bloodstack
release has been signed yet, no release key exists in this
repository, and 0 shipped, 0 QC_PASSED** until Luna QC returns PASS.
Blood's cryptography is unaudited upstream; a signature made with
this tool proves a manifest was signed by whoever holds the seed,
nothing about audit or certification.

## Formats

Release manifest (`<package>-vX.Y.Z.manifest`), canonical text,
LF endings, final newline, nothing else:

```text
bloodstack-release-manifest-v1
package: <lowercase package name>
version: <X.Y.Z, no leading zeros>
<sha256 of artifact>  <artifact basename>
...one line per artifact, sorted strictly by basename, no duplicates
```

Artifact names are basenames only (`[A-Za-z0-9._+-]`, no slash, no
leading dot): a manifest can never point outside the release
directory. The signing input is domain-separated:
`bloodstack-signed-release-v1\0<manifest byte length>:<manifest bytes>`.

Signature file (`<package>-vX.Y.Z.manifest.sig`), exactly five lines:

```text
bloodstack-release-signature-v1
alg: ed25519
public-key: <64 lowercase hex>
manifest-sha256: <64 lowercase hex>
signature: <128 lowercase hex>
```

## Verify is fail-closed

`verify` takes the public key **pinned out of band** as an argument.
The key inside the signature file is never trusted on its own: it
must equal the pinned key exactly. Verification refuses, with a
nonzero exit and nothing trusted: a non-canonical manifest (CRLF,
unsorted or duplicate artifacts, extra lines, missing final
newline, traversal names), an `alg` other than `ed25519`, uppercase
or malformed hex, a manifest hash that does not match, a
small-order or non-canonical public key or signature `R` point, a
signature scalar `S >= L`, and of course a signature that does not
verify. There is no warn-and-continue path.

## Keys are caller-managed

The signer supplies a 32-byte Ed25519 seed as 64 lowercase hex
chars in a file outside the repository (generate it with a CSPRNG,
store it like any release secret, never commit or log it).
`pubkey` derives the public key to pin. Rotation is: pin the new
public key, re-sign; old signatures then fail closed. This tool
maintains no key registry, enrolment, or revocation — publishing
the pinned key through a trusted channel is a release-process duty
that is still planned, as is the registry publishing flow itself.

## Commands

```sh
cd tools/release-signing
blood run . -- pubkey /path/to/seed.hex
blood run . -- sign /path/to/seed.hex <manifest> <manifest.sig>   # refuses to overwrite
blood run . -- verify <pinned-public-key-hex> <manifest> <manifest.sig>
blood check . && blood test .   # adversarial suite, also run by ci-smoke.sh
```
