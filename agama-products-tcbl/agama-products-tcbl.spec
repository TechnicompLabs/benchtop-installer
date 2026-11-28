#
# spec file for package agama-products-tcbl
# Technicomp Benchtop Linux - the product definition, settings and logo for the
# Agama installer.
#
Name:           agama-products-tcbl
Version:        0.1.0
Release:        0
Summary:        Technicomp Benchtop Linux product for the Agama installer
License:        MIT
URL:            https://github.com/TechnicompLabs/benchtop-installer
Source0:        tcbl.yaml
# the settings Agama loads at its start: TCBL's repository above openSUSE's,
# and required packages only
Source1:        autoinst.json
# keeps Agama from starting the installation once it has loaded them
Source2:        50-tcbl-agama.conf
BuildRequires:  distribution-logos-tc-benchtop
BuildArch:      noarch

%description
For Agama's installer image. The Technicomp Benchtop Linux product definition:
openSUSE's repositories, the patterns, the disk layout and the boot loader; its
logo; and the settings that Agama loads at its start (/autoinst.json), which
add TCBL's repository with a priority above openSUSE's and install required
packages only. An initrd option keeps Agama from starting the installation
once it has loaded them.

%prep

%build

%install
install -Dm644 %{SOURCE0} %{buildroot}%{_datadir}/agama/products.d/tcbl.yaml
install -Dm644 %{_datadir}/pixmaps/distribution-logos/square-hicolor.svg \
    %{buildroot}%{_datadir}/agama/web_ui/assets/logos/TCBL.svg
install -Dm644 %{SOURCE1} %{buildroot}/autoinst.json
install -Dm644 %{SOURCE2} %{buildroot}%{_prefix}/lib/dracut/dracut.conf.d/50-tcbl-agama.conf

%files
%dir %{_datadir}/agama
%dir %{_datadir}/agama/products.d
%{_datadir}/agama/products.d/tcbl.yaml
%dir %{_datadir}/agama/web_ui
%dir %{_datadir}/agama/web_ui/assets
%dir %{_datadir}/agama/web_ui/assets/logos
%{_datadir}/agama/web_ui/assets/logos/TCBL.svg
/autoinst.json
%dir %{_prefix}/lib/dracut
%dir %{_prefix}/lib/dracut/dracut.conf.d
%{_prefix}/lib/dracut/dracut.conf.d/50-tcbl-agama.conf

%changelog
