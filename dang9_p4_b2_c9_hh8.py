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

def bt_dang9_p4_b2_c9_hh8(self):
    # Dạng 9: Dựng hai tam giác đều phía ngoài và chứng minh đồng dạng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ib = randint(3, 6)
        ic = randint(4, 8)
        id_val = randint(2, 5)
        ia = Fraction(ic * id_val, ib)

        tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (B) at (1.5,0);
\\coordinate (C) at (4.8,0);
\\coordinate (A) at (2.8,2.6);
\\coordinate (D) at (-0.1,2.4);
\\coordinate (E) at (6.05,2.43);
\\coordinate (I) at (intersection of B--E and C--D);
\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D)--(B) (A)--(E)--(C) (B)--(E) (C)--(D);
\\draw[line width=1pt, dashed] (A)--(I);
\\fill (A) circle (1pt) node[above] {$A$};
\\fill (B) circle (1pt) node[below] {$B$};
\\fill (C) circle (1pt) node[below] {$C$};
\\fill (D) circle (1pt) node[left] {$D$};
\\fill (E) circle (1pt) node[right] {$E$};
\\fill (I) circle (1pt) node[below] {$I$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Cho tam giác $ABC$ nhọn. Vẽ ra phía ngoài tam giác này các tam giác đều $ABD$ và $ACE$. Gọi $I$ là giao điểm của $BE$ và $CD$ ($I$ nằm trong góc $BAC$). %s
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta ABE = \\Delta ADC$, từ đó suy ra $\\widehat{BIC} = 120^\\circ$.
\\item Chứng minh $\\Delta IBD \\sim \\Delta ICA$. Biết $IB = %s\\text{ cm}$, $IC = %s\\text{ cm}$, $ID = %s\\text{ cm}$, hãy tính độ dài đoạn thẳng $IA$.
\\end{enumEX}""" % (tikz, ib, ic, id_val))

        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Vì $\\Delta ABD$ và $\\Delta ACE$ là các tam giác đều nên $AB = AD$, $AE = AC$ và $\\widehat{DAB} = \\widehat{EAC} = 60^\\circ$.\\\\
Ta có $\\widehat{BAE} = \\widehat{BAC} + \\widehat{CAE} = \\widehat{BAC} + 60^\\circ$ và $\\widehat{DAC} = \\widehat{BAC} + \\widehat{DAB} = \\widehat{BAC} + 60^\\circ$, suy ra $\\widehat{BAE} = \\widehat{DAC}$.\\\\
Xét $\\Delta ABE$ và $\\Delta ADC$, ta có: $AB = AD$, $\\widehat{BAE} = \\widehat{DAC}$, $AE = AC$.\\\\
Vậy $\\Delta ABE = \\Delta ADC$ (c.g.c), suy ra $\\widehat{ABE} = \\widehat{ADC}$.\\\\
Xét $\\Delta IBC$ có $\\widehat{IBC} + \\widehat{ICB} = (\\widehat{ABC} - \\widehat{ABE}) + (\\widehat{ACB} + \\widehat{ACD}) = \\widehat{ABC} + \\widehat{ACB} - \\widehat{ADC} + \\widehat{ACD}$.\\\\
Trong $\\Delta ADC$ có $\\widehat{ADC} + \\widehat{ACD} = 180^\\circ - \\widehat{DAC} = 120^\\circ - \\widehat{BAC}$, mà $\\widehat{ABC} + \\widehat{ACB} = 180^\\circ - \\widehat{BAC}$.\\\\
Suy ra $\\widehat{IBC} + \\widehat{ICB} = 60^\\circ$, do đó $\\widehat{BIC} = 180^\\circ - 60^\\circ = 120^\\circ$.
\\item Xét $\\Delta IBD$ và $\\Delta ICA$, ta có:\\\\
$\\widehat{IDB} = 60^\\circ - \\widehat{ADC} = 60^\\circ - \\widehat{ABE} = \\widehat{IAC}$ (vì $\\widehat{AIC} = 60^\\circ$ và $\\widehat{IAC} = 60^\\circ - \\widehat{ABE}$);\\\\
$\\widehat{DIB} = 180^\\circ - \\widehat{BIC} = 60^\\circ = \\widehat{AIC}$.\\\\
Vậy $\\Delta IBD \\sim \\Delta ICA$ (g.g), suy ra $\\dfrac{IB}{IC} = \\dfrac{ID}{IA}$.\\\\
Thay số: $IA = \\dfrac{IC \\cdot ID}{IB} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (cm)}$.
\\end{enumEX}""" % (ic, id_val, ib, fmt_num(ia)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
     
    return content
