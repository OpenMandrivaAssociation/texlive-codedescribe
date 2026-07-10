%global tl_name codedescribe
%global tl_revision 79142

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.24c
Release:	%{tl_revision}.1
Summary:	LaTeX code description and documentation
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/codedescribe
License:	lppl1.3c agpl3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/codedescribe.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/codedescribe.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
BuildRequires:	texlive-tlpkg
%texlive_base_requires
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package aims to document both document level as well package/class
level commands. It is fully implemented using expl3. Besides that the
scontents and listing packages are used to typeset code snippets.

