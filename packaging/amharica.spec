# CI builds with: rpmbuild -ba --define "ver X.Y.Z" packaging/amharica.spec
%{!?ver: %global ver 0.1.0}

Name:           amharica
Version:        %{ver}
Release:        1%{?dist}
Summary:        Amharic input method for IBus
License:        MIT
URL:            https://github.com/serdesiyont/amharica
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  make
BuildRequires:  python3
BuildRequires:  python3-gobject-base
BuildRequires:  ibus-libs
Requires:       ibus
Requires:       python3-gobject-base

%description
Amharica is an IBus input method for typing Amharic in the Ethiopic script
with a Latin keyboard. Type a consonant, then a vowel key to pick the form;
x types the አ row, y selects the 5th order, and Ctrl+digits type Ethiopic
numerals.

%prep
%autosetup

%build
# nothing to build

%install
%make_install PREFIX=%{_prefix} VERSION=%{version}

%check
make test

%files
%license LICENSE
%doc README.md
%{_datadir}/amharica/
%{_datadir}/ibus/component/amharica.xml
