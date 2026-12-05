# benchtop-installer

The installer of Technicomp Benchtop Linux is Agama's own image with a TCBL product, built on OBS in home:technicomp:benchtop:installer from the released Tumbleweed snapshot. It installs over the network: OBS can build an offline Agama medium only from Factory's unreleased packages, and TCBL stays downstream of the snapshots. TCBL configures Agama the two ways its documentation gives, a product file and a settings profile.

- `agama-products-tcbl/` - for the installer image. Built in home:technicomp:benchtop through scmsync.
  - `tcbl.yaml` - the product: Tumbleweed's repositories, the patterns (TCBL's, and openSUSE's `selinux`, for whose name Agama puts `security=selinux` on the kernel command line), the disk layout (one read-only Btrfs root for the whole disk, with MicroOS's subvolumes) and systemd-boot. The package adds TCBL's logo.
  - `autoinst.json` - the settings profile, at the root of the image, where Agama looks for one. It sets the default time zone to UTC, where Agama's own default is Europe/Berlin (the user chooses the zone under Language and region). A `postPartitioning` script adds the `discard` option to the installed system's `/etc/crypttab`, because Agama writes that file without it and has no setting for it, and an encrypted SSD would otherwise never be trimmed; it runs before the initrd is built and the TPM is enrolled. It adds TCBL's repository with priority 90, above openSUSE's, so that TCBL's builds of openSUSE packages are the ones installed (a product file's repositories have no priority), and installs required packages only, as TCBL's images always have. Agama leaves the repository in the installed system under the alias that tc-benchtop-settings' `repo-tcbl.repo` has.
  - `50-tcbl-agama.conf` - a dracut option that puts `inst.install=0` into the image's initrd: Agama loads the profile and waits for the user, where it would otherwise start the installation at once.
- `tc-benchtop-build-key/` - the public key of the OBS project, which signs TCBL's packages and repository, in the directory where openSUSE-build-key keeps openSUSE's keys and Agama imports the keys it trusts. `update.sh` refreshes the copy when OBS reissues the key, and accepts only the same key; a workflow (`.github/workflows/build-key.yml`) runs it once a week. Built through scmsync.
- `agama-installer/` - the installer image: a link to openSUSE:Factory's `agama-installer` with one patch (`tcbl-profile.diff`), which adds a `TCBL` profile: openSUSE's, with `agama-products-tcbl` in place of `agama-products-opensuse`, with `tc-benchtop-build-key`, with `tc-benchtop-settings-rpm`, whose rpm macro then applies to every package that Agama installs, and with the Technicomp boot menu theme and logos (`grub2-branding-tc-benchtop`, `distribution-logos-tc-benchtop`) in place of openSUSE's.

TCBL supports disks from 256 GB. The product file's minimum is only what an installation needs.

## License

MIT.
