Name:           zip
Version:        3.0
Release:        1%{?dist}
Summary:        A file archiving and compression program
Summary(ru):    Программа для архивирования и сжатия файлов

License:        Info-ZIP
URL:            http://downloads.sourceforge.net/infozip
Source0:        http://downloads.sourceforge.net/infozip/zip30.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

%description
Zip is a file archiving and compression program. It supports the ZIP format and can
create, extract, and manage ZIP archives.

%description -l ru
Zip — программа для архивирования и сжатия файлов. Поддерживает формат ZIP и
позволяет создавать, извлекать и управлять ZIP-архивами.

%prep
%autosetup -n zip30

%build
make -f unix/Makefile generic \
    CC="gcc -std=gnu89" \
    %{?_smp_mflags}

%install
install -v -m 0755 -d %{buildroot}%{_bindir}
make %{?_smp_mflags} \
    -f unix/Makefile install \
    prefix=%{buildroot}/%{_prefix} \
    MANDIR=%{buildroot}%{_mandir}/man1

%files
%{_bindir}/*
%{_mandir}/man1/*

%changelog
* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 3.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
