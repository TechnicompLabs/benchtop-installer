#
# spec file for package tc-benchtop-build-key
# Technicomp Benchtop Linux - the public key that signs its packages, kept as
# openSUSE-build-key keeps openSUSE's.
#
Name:           tc-benchtop-build-key
Version:        1.0
Release:        0
Summary:        The public key that signs Technicomp Benchtop Linux packages
License:        MIT
URL:            https://github.com/TechnicompLabs/benchtop-installer
# the key of the OBS project home:technicomp (update.sh)
Source0:        gpg-pubkey-9f72b2da.asc
BuildArch:      noarch

%description
The public key of the OBS project home:technicomp, which signs the packages and
repositories of Technicomp Benchtop Linux, in the directory where
openSUSE-build-key keeps openSUSE's keys. The Agama installer imports the keys
it finds there.

%prep

%build

%install
install -Dm644 %{SOURCE0} %{buildroot}%{_prefix}/lib/rpm/gnupg/keys/gpg-pubkey-9f72b2da.asc

%files
%dir %{_prefix}/lib/rpm/gnupg
%dir %{_prefix}/lib/rpm/gnupg/keys
%{_prefix}/lib/rpm/gnupg/keys/gpg-pubkey-9f72b2da.asc

%changelog
