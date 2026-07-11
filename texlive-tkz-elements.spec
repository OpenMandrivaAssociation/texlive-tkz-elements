%global tl_name tkz-elements
%global tl_revision 78679

Name:		texlive-%{tl_name}
Epoch:		1
Version:	5.06c
Release:	%{tl_revision}.1
Summary:	A Lua library for drawing Euclidean geometry with TikZ or tkz-euclide
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/tkz/tkz-elements
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/tkz-elements.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/tkz-elements.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides a library written in Lua, allowing to make all the
necessary calculations to define the objects of a Euclidean geometry
figure. You need to compile with LuaLaTeX. The definitions and
calculations are only done with Lua. The main possibility of programming
proposed is oriented "object programming" with object classes like
point, line, triangle, circle and now, conic. For the moment, once the
calculations are done, it is tkz-euclide or TikZ which allows the
drawings.

