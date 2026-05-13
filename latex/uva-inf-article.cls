% LaTeX class for articles and generic documents.
% Modified UvA-style article class with a full title page and automatic TOC.

\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{uva-inf-article}
\LoadClass[10pt]{article}

\RequirePackage{verbatim}
\RequirePackage{attachfile2}
\RequirePackage{etoolbox}
\RequirePackage{xparse}
\RequirePackage{pgffor}
\RequirePackage{arrayjobx}
\RequirePackage{graphicx}
\RequirePackage{fancyhdr}
\RequirePackage{lastpage}
\RequirePackage[document]{ragged2e}
\RequirePackage{lipsum}
\RequirePackage{translations}
\RequirePackage{ifthen}
\RequirePackage{xstring}
\RequirePackage[a4paper, left=30mm, right=30mm, top=30mm, bottom=30mm, marginpar=25mm]{geometry}
\RequirePackage[utf8]{inputenc}
\RequirePackage{csquotes}
\RequirePackage{tikz}
\RequirePackage{xfp}
\RequirePackage{hyperref}
\RequirePackage[scaled=0.92]{helvet}

%------------------------------------------------------------------------------
% TRANSLATIONS
%------------------------------------------------------------------------------

\DeclareTranslation{dutch}{supervisor}{Supervisor}
\DeclareTranslation{english}{supervisor}{Supervisor}

\DeclareTranslation{dutch}{of}{van}
\DeclareTranslation{english}{of}{of}

\DeclareTranslation{dutch}{page}{pagina}
\DeclareTranslation{english}{page}{page}

\DeclareTranslation{dutch}{lecturer}{Docent}
\DeclareTranslation{english}{lecturer}{Lecturer}

\DeclareTranslation{dutch}{group}{Practicumgroep}
\DeclareTranslation{english}{group}{Group}

\DeclareTranslation{dutch}{course}{Cursus}
\DeclareTranslation{english}{course}{Course}

\DeclareTranslation{dutch}{course_id}{Vakcode}
\DeclareTranslation{english}{course_id}{Course code}

\DeclareTranslation{dutch}{words}{woorden}
\DeclareTranslation{english}{words}{words}

\DeclareTranslation{dutch}{uva_logo}{logo/logoUvA_nl}
\DeclareTranslation{english}{uva_logo}{logo/logoUvA_en}

%------------------------------------------------------------------------------
% METADATA
%------------------------------------------------------------------------------

\newcommand*{\assignment}[1]{\gdef\@assignment{#1}}
\newcommand*{\@assignment}{$\backslash assignment\{\}$ is unset}

\newcommand*{\assignmenttype}[1]{\gdef\@assignmenttype{#1}}
\newcommand*{\@assignmenttype}{$\backslash assignmenttype\{\}$ is unset}

\newcommand*{\supervisor}[1]{\gdef\@supervisor{#1}}
\newcommand*{\tutor}[1]{\gdef\@supervisor{#1}}
\newcommand*{\@supervisor}{}

\newcommand*{\mentor}[1]{\gdef\@mentor{#1}}
\newcommand*{\@mentor}{}

\newcommand*{\group}[1]{\gdef\@group{#1}}
\newcommand*{\@group}{}

\newcommand*{\docent}[1]{\gdef\@docent{#1}}
\newcommand*{\@docent}{}

\newcommand*{\course}[1]{\gdef\@course{#1}}
\newcommand*{\@course}{}

\newcommand*{\courseid}[1]{\gdef\@courseid{#1}}
\newcommand*{\@courseid}{}

\newcounter{authorcount}
\setcounter{authorcount}{0}

\newcounter{uvacount}
\setcounter{uvacount}{0}

\newcommand\setprefix[2]{\expandafter\def\csname#1\endcsname{#2}}
\newcommand\getprefix[1]{\csname#1\endcsname}

\NewDocumentCommand\authors{>{\SplitList{;}}m}{
    \ProcessList{#1}{\addauthor}
}

\newcommand\addauthor[1]{
    \stepcounter{authorcount}
    \setprefix{author\arabic{authorcount}}{#1}
}

\renewcommand{\author}[1]{
    \addauthor{#1}
}

\NewDocumentCommand\uvanetids{>{\SplitList{;}}m}{
    \ProcessList{#1}{\adduvanetid}
}

\newcommand\adduvanetid[1]{
    \stepcounter{uvacount}
    \setprefix{uva\arabic{uvacount}}{#1}
}

\newcommand\uvanetid[1]{
    \adduvanetid{#1}
}

%------------------------------------------------------------------------------
% DECORATION
%------------------------------------------------------------------------------

\newcommand{\andreas}[5][1.0]{
    \begin{scope}[shift={(#2,#3)},rotate=45,scale=#4,transparency group,opacity=#1]
        \fill[fill=#5] (0,0) -- (0,1) -- (3,1) -- (3,0);
        \fill[fill=#5] (1,-1) -- (2,-1) -- (2,2) -- (1,2);
    \end{scope}
}

\newcommand{\andreasline}{
    \centering\begin{tikzpicture}
        \newcommand\numcross{29}
        \foreach \n in {1,...,\the\numexpr\numcross\relax} {
            \andreas[\fpeval{0.9*sin((\n + 1)*pi/(\numcross+2))}]{0.5*\n}{0}{0.10}{black}
        }
    \end{tikzpicture}
}

\newcommand{\andreaslineslim}{
    \centering\begin{tikzpicture}[baseline]
        \newcommand\numcross{74}
        \foreach \n in {1,...,\the\numexpr\numcross\relax} {
            \andreas[0.75]{0.2*\n}{0}{0.04}{black}
        }
    \end{tikzpicture}
}

\newcommand{\uvalogo}[1]{%
    \IfFileExists{\GetTranslation{uva_logo}.pdf}{%
        \includegraphics[width=#1]{\GetTranslation{uva_logo}.pdf}%
    }{%
        \IfFileExists{\GetTranslation{uva_logo}.png}{%
            \includegraphics[width=#1]{\GetTranslation{uva_logo}.png}%
        }{%
            \begin{minipage}{#1}
                \centering\large\textsc{University of Amsterdam}
            \end{minipage}%
        }%
    }%
}

%------------------------------------------------------------------------------
% WORD COUNT
%------------------------------------------------------------------------------

\newcommand{\quickwordcount}[1]{%
  \immediate\write18{texcount -1 -sum=1,1,1,0,0,1,1. -merge -q -nobib #1.tex > #1-words.sum }%
  \input{#1-words.sum} {\GetTranslation{words}}%
}

\newcommand{\detailtexcount}[1]{%
  \immediate\write18{texcount -merge -sum=1,0,1,0,0,1,1. -q #1.tex > #1.wcdetail }%
  \verbatiminput{#1.wcdetail}%
}

%------------------------------------------------------------------------------
% SETTINGS
%------------------------------------------------------------------------------

\reversemarginpar
\attachfilesetup{color=0 0 1}
\setlength{\RaggedRightParindent}{2em}

%------------------------------------------------------------------------------
% HEADERS, FOOTERS AND SECTIONS
%------------------------------------------------------------------------------

\pagestyle{fancy}
\setlength{\headheight}{28pt}
\renewcommand{\headrulewidth}{0pt}

\lhead{\uvalogo{5cm}}
\chead{\raisebox{-\baselineskip}{\andreaslineslim}}
\rhead{\footnotesize \textsc{\@assignmenttype\\ \@assignment}}

\lfoot{}

\cfoot{\raisebox{\baselineskip}{\andreaslineslim}}
\rfoot{\small \textsc{\GetTranslation{page} \thepage\ \GetTranslation{of} \pageref{LastPage}}}

\fancypagestyle{tocstyle}
{
    \fancyhf{}
    \renewcommand{\headrulewidth}{0pt}
    \lhead{\uvalogo{5cm}}
    \chead{\raisebox{-\baselineskip}{\andreaslineslim}}
    \rhead{\footnotesize \textsc{\@assignmenttype\\ \@assignment}}
    \cfoot{\raisebox{\baselineskip}{\andreaslineslim}}
    \rfoot{\small \textsc{\GetTranslation{page} \thepage\ \GetTranslation{of} \pageref{LastPage}}}
}

\def\addlines#1{%
  \IfSubStr{#1}{ }{%
    \saveexpandmode
    \expandarg
    \StrSubstitute{#1}{ }{\noexpand\\}}{#1}}
    \restoreexpandmode

\newcommand{\sectionauthor}[2][]{
\section[#2]{#2\protect\marginpar{\raggedleft\noindent\normalfont\footnotesize #1}}
}

\newcommand{\subsectionauthor}[2][]{
\subsection[#2]{#2\protect\marginpar{\raggedleft\noindent\normalfont\footnotesize #1}}
}

\renewcommand*\l@section{\@dottedtocline{1}{0em}{2.4em}}

%------------------------------------------------------------------------------
% TITLE PAGE AND TABLE OF CONTENTS
%------------------------------------------------------------------------------

\renewcommand*{\maketitle}{%
\begin{titlepage}
\thispagestyle{empty}
\begin{center}

\vspace*{0.4cm}

\uvalogo{7cm}

\vfill

\begin{minipage}{0.92\textwidth}
    \centering
    {\Large \bfseries \@title}
\end{minipage}

\vspace{0.55cm}

{\large \textsc{\@assignment}}\\[0.3cm]
{\normalsize \textsc{\@assignmenttype}}

\vspace{0.6cm}

\andreasline

\vspace{0.5cm}

{\large \@date}

\vfill

\begin{minipage}{0.82\textwidth}
    \centering
    {\fontfamily{phv}\selectfont
    {\scriptsize\scshape Name}\\[0.08cm]
    {\large \getprefix{author1}}\\[0.32cm]
    {\scriptsize\scshape ID}\\[0.08cm]
    {\large \getprefix{uva1}}\\[0.32cm]
    {\scriptsize\scshape Supervisor}\\[0.08cm]
    {\large \@supervisor}
    }
\end{minipage}

\vspace{0.45cm}

\begin{minipage}{0.72\textwidth}
    \centering
    \ifdefempty{\@course}{}{
        {\footnotesize\scshape \GetTranslation{course}}\\[0.06cm]
        {\normalsize \@course}\\[0.24cm]
    }
    \ifdefempty{\@courseid}{}{
        {\footnotesize\scshape \GetTranslation{course_id}}\\[0.06cm]
        {\normalsize \@courseid}\\[0.24cm]
    }
    \ifdefempty{\@group}{}{
        {\footnotesize\scshape \GetTranslation{group}}\\[0.06cm]
        {\normalsize \@group}\\[0.24cm]
    }
    \ifdefempty{\@docent}{}{
        {\footnotesize\scshape \GetTranslation{lecturer}}\\[0.06cm]
        {\normalsize \@docent}\\[0.24cm]
    }
    \ifdefempty{\@mentor}{}{
        {\footnotesize\scshape Mentor}\\[0.06cm]
        {\normalsize \@mentor}\\[0.24cm]
    }
\end{minipage}

\vfill

\end{center}
\end{titlepage}

\clearpage
\setcounter{page}{2}
\thispagestyle{tocstyle}
\tableofcontents
\clearpage
}
