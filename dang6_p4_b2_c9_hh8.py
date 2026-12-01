# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = f"{val:.6f}".rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return f"\\dfrac{{{val.numerator}}}{{{val.denominator}}}"
    return str(val)

def bt_dang6_p4_b2_c9_hh8(self):
    # Dạng 6: Hình bình hành và đẳng thức tích qua hai cặp tam giác đồng dạng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ef = randint(3, 6)
        fg = randint(5, 10)
        eg = ef + fg
        ae_sq = ef * eg

        tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (D) at (0,0);
\\coordinate (C) at (3.6,0);
\\coordinate (A) at (1.2,2.4);
\\coordinate (B) at (4.8,2.4);
\\coordinate (G) at (6.0,0);
\\coordinate (F) at (4.08,1.44);
\\coordinate (E) at (2.88,1.44);
\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (B)--(D) (C)--(G) (A)--(G);
\\fill (A) circle (1pt) node[above left] {$A$};
\\fill (B) circle (1pt) node[above] {$B$};
\\fill (C) circle (1pt) node[below] {$C$};
\\fill (D) circle (1pt) node[below left] {$D$};
\\fill (E) circle (1pt) node[below left] {$E$};
\\fill (F) circle (1pt) node[above right] {$F$};
\\fill (G) circle (1pt) node[below right] {$G$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Cho hình bình hành $ABCD$. Một đường thẳng đi qua $A$ cắt đoạn thẳng $BD$ tại $E$, cắt cạnh $BC$ tại $F$ và cắt tia $DC$ tại $G$. %s
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta EAD \\sim \\Delta EFB$ và $\\Delta EAB \\sim \\Delta EGD$.
\\item Chứng minh đẳng thức $AE^2 = EF \\cdot EG$. Biết $EF = %s\\text{ cm}$, $FG = %s\\text{ cm}$, hãy tính độ dài đoạn thẳng $AE$.
\\end{enumEX}""" % (tikz, ef, fg))

        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Vì $ABCD$ là hình bình hành nên $AD // BC$ và $AB // DC$.\\\\
Xét $\\Delta EAD$ và $\\Delta EFB$, ta có:\\\\
$\\widehat{EAD} = \\widehat{EFB}$ (hai góc so le trong do $AD // BC$);\\\\
$\\widehat{AED} = \\widehat{FEB}$ (hai góc đối đỉnh).\\\\
Vậy $\\Delta EAD \\sim \\Delta EFB$ (g.g).\\\\
Xét $\\Delta EAB$ và $\\Delta EGD$, ta có:\\\\
$\\widehat{EAB} = \\widehat{EGD}$ (hai góc so le trong do $AB // DG$);\\\\
$\\widehat{AEB} = \\widehat{GED}$ (hai góc đối đỉnh).\\\\
Vậy $\\Delta EAB \\sim \\Delta EGD$ (g.g).
\\item Từ $\\Delta EAD \\sim \\Delta EFB$ suy ra $\\dfrac{AE}{EF} = \\dfrac{ED}{EB}$ (1).\\\\
Từ $\\Delta EAB \\sim \\Delta EGD$ suy ra $\\dfrac{EG}{AE} = \\dfrac{ED}{EB}$ (2).\\\\
Từ (1) và (2) suy ra $\\dfrac{AE}{EF} = \\dfrac{EG}{AE}$, hay $AE^2 = EF \\cdot EG$.\\\\
Ta có $EG = EF + FG = %s + %s = %s\\text{ (cm)}$.\\\\
Thay số vào đẳng thức trên: $AE^2 = %s \\cdot %s = %s$, suy ra $AE = \\sqrt{%s}\\text{ cm}$.
\\end{enumEX}""" % (ef, fg, eg, ef, eg, ae_sq, ae_sq))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
     
    return content
