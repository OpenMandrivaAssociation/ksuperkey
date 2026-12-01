Name:		ksuperkey
Summary:	A service to an open application launcher in KDE with Super key
Version:	0.4
Release:	1
Group:		Graphical desktop/KDE
License:	GPLv3+
Url:		https://github.com/hanschen/ksuperkey
Source:		https://github.com/hanschen/ksuperkey/archive/v%{version}/%{name}-%{version}.tar.gz
BuildRequires:	make
BuildRequires:	pkgconfig(x11)
BuildRequires:	pkgconfig(xtst)

%description
KSuperKey allows you to open the application launcher in KDE Plasma Desktop
using the Super key (also known as the "Windows key"). If you hold down the
Super key it will still act as a modifier key, allowing you to use it for
other keyboard shortcuts.

KSuperKey is a small application that runs in the background as a daemon.
It was forked from xcape by Albin Olsson: https://github.com/alols/xcape

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}
%{_datadir}/autostart/%{name}.desktop

#------------------------------------------------------------------------------

%prep
%setup -q

%build
%set_build_flags
%make_build

%install
%make_install PREFIX=%{_prefix}
install -D -m 644 %{name}.desktop %{buildroot}%{_datadir}/autostart/%{name}.desktop

