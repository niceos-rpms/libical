Name:           libical
Version:        3.0.19
Release:        1%{?dist}
Summary:        Library for working with iCalendar and vCard formats
Summary(ru):    Библиотека для работы с форматами iCalendar и vCard
License:        LGPL-2.1-or-later
URL:            https://github.com/libical/libical
Source0:        https://github.com/libical/libical/releases/download/v%{version}/libical-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  cmake
BuildRequires:  doxygen, gtk-doc
BuildRequires:  glib-devel
BuildRequires:  icu
BuildRequires:  vala

Provides:       libical-glib = %{version}-%{release}

%description
libical is an implementation of the iCalendar standard for working with calendar
data. It provides APIs for creating, parsing, and manipulating calendar events and
tasks, supporting iCal and vCal formats. The library is used by various applications
for calendaring and scheduling.

%description -l ru
Библиотека libical предоставляет реализацию стандарта iCalendar для работы с
календарными данными. Она позволяет создавать, анализировать и манипулировать
календарными событиями и задачами, поддерживая форматы iCal и vCal. Библиотека
используется в различных приложениях для управления календарями и планированием.

%package        devel
Summary:        Development files for applications using libical library
Summary(ru):    Файлы для разработки приложений с использованием libical
Requires:       %{name} = %{version}-%{release}
Provides:       libical-glib-devel = %{version}-%{release}

%description -n %{name}-devel
Developer files for libical, including headers, pkg-config metadata, and linker
symlinks for building applications against libical.

%description -l ru -n %{name}-devel
Подпакет devel содержит файлы разработчика для библиотеки libical, включая заголовочные
файлы и библиотеки для разработки приложений, использующих libical.

%prep
%autosetup

# RU: Исправление несовместимости с ICU версии 75 или новее (сохраняем исходную правку).
# EN: Fix incompatibility with ICU 75+ (keep the original adjustment).
sed -i '/getKeywordValuesForLocale/s/NULL/""/' src/libical/icalrecur.c

%build
%cmake \
    -DCMAKE_INSTALL_PREFIX=%{_prefix} \
    -DCMAKE_BUILD_TYPE=Release \
    -DSHARED_ONLY=yes \
    -DICAL_BUILD_DOCS=false \
    -DICAL_BUILD_EXAMPLES=false \
    -DGOBJECT_INTROSPECTION=true \
    -DICAL_GLIB_VAPI=true
%cmake_build

%install
%cmake_install

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license LICENSE
%doc README.md
%{_libdir}/libical*.so.*
%{_libdir}/libical-glib.so.*
%{_libdir}/girepository-1.0/ICal-3.0.typelib
%{_libdir}/girepository-1.0/ICalGLib-3.0.typelib

%files devel
%{_includedir}/libical
%{_includedir}/libical-glib
%{_libdir}/libical*.so
%{_libdir}/cmake/LibIcal
%{_libexecdir}/libical
%{_libdir}/pkgconfig/libical-glib.pc
%{_libdir}/pkgconfig/libical.pc
%{_datadir}/gir-1.0/ICal-3.0.gir
%{_datadir}/gir-1.0/ICalGLib-3.0.gir
%{_datadir}/vala/vapi/libical-glib.vapi

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 3.0.19-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
