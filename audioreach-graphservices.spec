%global debug_package %{nil}

Name:           audioreach-graphservices
Version:        1.0.2
Release:        2%{?dist}
Summary:        AudioReach graph service libraries
License:        BSD-3-Clause
URL:            https://github.com/Audioreach/audioreach-graphservices
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
Patch0:         0001-gsl-skip-amdb-registration-failure-for-LE-builds.patch
Patch1:         0001-api-Add-calibration-API-header-for-FNN_PLUS.patch
Patch2:         0001-acdb-fix-status-overwrite-by-HW-Accel-check-in-AcdbG.patch

ExclusiveArch:  aarch64

BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkg-config
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  gcc
BuildRequires:  audioreach-linux-devel
BuildRequires:  diag-devel

%description
Provides cross-platform libraries for managing audio graphs
in the AudioReach framework, including setup, control,
data exchange, and calibration handling.

%package        devel
Summary:        AudioReach graphservices - development files
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
AudioReach graph service libraries — development files.
Provides cross-platform libraries for managing audio graphs
in the AudioReach framework, including setup, control,
data exchange, and calibration handling.

This package contains library headers and pkg-config files for the shared
libraries shipped in the audioreach-graphservices package.

%prep
%autosetup -n %{name}-%{version} -p1

%build
autoreconf -fi
%configure \
    --with-glib \
    --without-cutils \
    --with-syslog \
    --without-dummy_diag \
    --with-libdiag_headers \
    --with-qcom \
    --with-audio_dma_support \
    --without-ats_transport_tcp_ip \
    --without-ats_data_logging \
    --with-msm-audio-ion-disable
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete
rm -f %{buildroot}%{_bindir}/ats_gateway

%files
%license LICENSE
%{_libdir}/*.so.*
%{_libdir}/libar-acdb.so
%{_libdir}/libar-ats.so

%files devel
%{_includedir}/*
%{_libdir}/libar-gsl.so
%{_libdir}/libar-gpr.so
%{_libdir}/libar-osal.so
%{_libdir}/libar-util.so
%{_libdir}/libar-spfhdrs.so
%{_libdir}/pkgconfig/*.pc

%changelog
* Mon Dec 01 2026 Chiluka Rohith <rchiluka@qti.qualcomm.com> - 1.0.2-3
- Enable real DIAG transport for ATS: switch --without-dummy_diag and
  add BuildRequires: diag-devel to support QACT over DIAG/USB.

* Thu Nov 05 2026 Karthik S <karthik.s@oss.qualcomm.com> - 1.0.2-2
- Add spf/api/modules/fnn_plus_calibration_api_fvxv.h, 
  defining MODULE_ID_FNN_PLUS and its calibration/configuration 
  parameter structures, needed to support the FNN_PLUS fluence.

* Tue Oct 27 2026 Febin Francis <ffrancis@qti.qualcomm.com> - 1.0.2-1
- Update to 1.0.2
- Install GPR headers under the gpr/ include namespace
- Fix memory-safety, leak and lock handling bugs

* Tue Sep 08 2026 Chiluka Rohith <rchiluka@qti.qualcomm.com> - 1.0.0-2
- Skip AMDB registration failure for LE builds to fix mixer_open failure

* Thu Jul 09 2026 Chiluka Rohith <rchiluka@qti.qualcomm.com> - 1.0.0-1
- Initial RPM packaging of audioreach-graphservices version 1.0.0
