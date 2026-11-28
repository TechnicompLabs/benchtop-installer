#
# spec file for package agama-products-tcbl
# Technicomp Benchtop Linux - the product definition and logo for the Agama
# installer, and the key that signs the installation medium's repository.
#
Name:           agama-products-tcbl
Version:        0.1.0
Release:        0
Summary:        Technicomp Benchtop Linux product for the Agama installer
License:        MIT
URL:            https://github.com/TechnicompLabs/benchtop-installer
Source0:        tcbl.yaml
# the public key of the OBS project home:technicomp (update.sh)
Source1:        gpg-pubkey-9f72b2da-68977be8.asc
BuildRequires:  distribution-logos-tc-benchtop
BuildArch:      noarch

%description
The Technicomp Benchtop Linux product definition for the Agama installer: its
patterns, disk layout and boot loader, and its logo. Also the public key of the
OBS project, where Agama imports the keys it trusts: the installation medium's
repository is signed with it.

%prep

%build

%install
install -Dm644 %{SOURCE0} %{buildroot}%{_datadir}/agama/products.d/tcbl.yaml
install -Dm644 %{_datadir}/pixmaps/distribution-logos/square-hicolor.svg \
    %{buildroot}%{_datadir}/agama/web_ui/assets/logos/TCBL.svg
install -Dm644 %{SOURCE1} \
    %{buildroot}%{_prefix}/lib/rpm/gnupg/keys/gpg-pubkey-9f72b2da-68977be8.asc

%files
%dir %{_datadir}/agama
%dir %{_datadir}/agama/products.d
%{_datadir}/agama/products.d/tcbl.yaml
%dir %{_datadir}/agama/web_ui
%dir %{_datadir}/agama/web_ui/assets
%dir %{_datadir}/agama/web_ui/assets/logos
%{_datadir}/agama/web_ui/assets/logos/TCBL.svg
%dir %{_prefix}/lib/rpm/gnupg
%dir %{_prefix}/lib/rpm/gnupg/keys
%{_prefix}/lib/rpm/gnupg/keys/gpg-pubkey-9f72b2da-68977be8.asc

%changelog
