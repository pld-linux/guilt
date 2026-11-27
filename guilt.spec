Summary:	Guilt (Git quilt) - queue-like functionality for git
Summary(pl.UTF-8):	Guilt (Git quilt) - funkcjonalność kolejek dla git
Name:		guilt
Version:	0.37.1
Release:	1
License:	GPL v2
Group:		Applications
Source0:	https://repo.or.cz/guilt.git/snapshot/v%{version}.tar.gz?/%{name}-%{version}.tar.gz
# Source0-md5:	de28c655ad2f27f6e304d5bd223c4d9f
URL:		https://repo.or.cz/guilt.git
BuildRequires:	asciidoc
BuildRequires:	xmlto
Requires:	git-core
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Guilt (Git Quilt) is a series of bash scripts which add a Mercurial
queues-like functionality and interface to git.

%description -l pl.UTF-8
Guilt (Git Quilt) to zestaw skryptów powłoki dodających do git podobną
do Mercurial funkcjonalność obsługi kolejek.

%prep
%setup -q -n %{name}-v%{version}-c94c364

%build
%{__make} -C Documentation html

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install install-doc \
	PREFIX=%{_prefix} \
	mandir=%{_mandir} \
	DESTDIR=$RPM_BUILD_ROOT

install -d html
cp -p Documentation/*.html html

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.md Documentation/{ChangeLog,Contributing,HOWTO}.md Documentation/{Features,Requirements} html
%{_mandir}/man1/*
%{_mandir}/man7/*
%attr(755,root,root) %{_bindir}/guilt
%dir %{_prefix}/lib/guilt
%attr(755,root,root) %{_prefix}/lib/guilt/guilt-*
%{_prefix}/lib/guilt/os.*
