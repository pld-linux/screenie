Summary:	Lightweight screen(1) frontend
Summary(pl.UTF-8):	Lekki frontend do programu screen(1)
Name:		screenie
Version:	20120406
Release:	1
License:	GPL v1+ or Artistic
Group:		Applications
Source0:	https://downloads.sourceforge.net/project/screenie/%{name}-%{version}.tar.gz
# Source0-md5:	b060ec8ac39b3e69e6d47e825135aa34
URL:		https://screenie.sourceforge.net/
BuildRequires:	rpm-perlprov
Requires:	screen
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Screenie is a small and lightweight GNU screen(1) frontend that is
designed to be a session handler that simplifies the process of
administrating detached jobs by providing an interactive menu.

%description -l pl.UTF-8
Screenie to mały i lekki frontend do programu GNU screen(1)
zaprojektowany do obsługi sesji upraszczający proces administrowania
odłączonymi zadaniami poprzez interaktywne menu.

%prep
%setup -q -n %{name}

%{__sed} -i -e '1s,^#!.*perl,#!%{__perl},' screenie

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{%{_bindir},%{_mandir}/man1}

install %{name} $RPM_BUILD_ROOT%{_bindir}
install screenie.1 $RPM_BUILD_ROOT%{_mandir}/man1

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGELOG LICENCE README
%attr(755,root,root) %{_bindir}/*
%{_mandir}/man1/screenie.1*
