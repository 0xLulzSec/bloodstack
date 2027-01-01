# release-signing

Pure-Blood signed-release tool for the Bloodstack umbrella:
canonical release manifest + Ed25519 signature file, `sign` and
fail-closed `verify` against an out-of-band pinned public key.
Format, key handling, and honest status (IN_QC, no release signed
yet, unaudited Blood crypto): [../../docs/SIGNED-RELEASES.md](../../docs/SIGNED-RELEASES.md).

```sh
blood check . && blood test .
blood run . -- pubkey /path/to/seed.hex
blood run . -- sign /path/to/seed.hex <manifest> <manifest.sig>
blood run . -- verify <pinned-public-key-hex> <manifest> <manifest.sig>
```

No key material lives in this repository; the seed file is
caller-managed and must never be committed.
