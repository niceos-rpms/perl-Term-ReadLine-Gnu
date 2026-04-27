Name:           perl-Term-ReadLine-Gnu
Version:        1.47
Release:        1%{?dist}
Summary:        Perl extension for the GNU Readline/History Library
Summary(ru):    Perl-расширение для библиотек GNU Readline/History

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Term-ReadLine-Gnu
Source0:        https://cpan.metacpan.org/authors/id/H/HA/HAYASHI/Term-ReadLine-Gnu-%{version}.tar.gz
Patch1:         https://src.fedoraproject.org/rpms/perl-Term-ReadLine-Gnu/raw/rawhide/f/0001-Force-TERM-vt100-for-readline-test.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  expect
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  ncurses-devel
BuildRequires:  perl
BuildRequires:  perl-devel
BuildRequires:  readline-devel >= 2.1

%{?perl_default_filter}

%description
An implementation of Term::ReadLine using the GNU Readline/History Library.

%description -l ru
Реализация Term::ReadLine, использующая библиотеки GNU Readline/History.

%prep
%autosetup -p1 -n Term-ReadLine-Gnu-%{version}

%build
# RU: Исправляем права и shebang'и, чтобы генераторы корректно видели Perl.
# EN: Fix permissions and shebangs so generators properly detect Perl.
find . -type f \
    -exec chmod 0664 '{}' \; \
    -exec sed -i 's,^#! */usr/local,#!%{_prefix},' '{}' \;

PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    OPTIMIZE="%{optflags}" \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install

find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete

find %{buildroot} -type f -name perllocal.pod -delete

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
# RU: Expect используется, чтобы получить PTY (как в реальном терминале) для readline-тестов.
# EN: Expect is used to get a PTY (as in a real terminal) for readline tests.
expect -c '
    spawn make test
    expect eof
    exit [lindex [wait] 3]
'

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files -f %{name}.files
%doc README.md
%{_bindir}/perlsh

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 1.47-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
