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

def bt_dang3_p4_b2_c9_hh8(self):
    # Dạng 3: Đẳng thức tích và hai cặp tam giác đồng dạng bắc cầu qua hai đường cao
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ab = randint(6, 12)
        ac = randint(ab + 2, 16)

        tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (B) at (1.5,0);
\\coordinate (C) at (5.5,0);
\\coordinate (A) at (2.8,3.2);
\\coordinate (E) at (4.55,1.12);
\\coordinate (F) at (1.92,1.03);
\\coordinate (H) at (2.8,1.25);
\\coordinate (K) at (-0.6,0);
\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(E) (C)--(F) (K)--(C) (K)--(E);
\\fill (A) circle (1pt) node[above] {$A$};
\\fill (B) circle (1pt) node[below] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\fill (E) circle (1pt) node[above right] {$E$};
\\fill (F) circle (1pt) node[above left] {$F$};
\\fill (H) circle (1pt) node[below right] {$H$};
\\fill (K) circle (1pt) node[below] {$K$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Cho tam giác $ABC$ nhọn ($AB < AC$, với $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$) có hai đường cao $BE$ và $CF$ cắt nhau tại $H$. %s
\\begin{enumEX}[a)]{1}
\\item Chứng minh $AE \\cdot AC = AF \\cdot AB$ và $\\Delta AEF \\sim \\Delta ABC$.
\\item Đường thẳng $EF$ cắt đường thẳng $BC$ tại $K$. Chứng minh rằng $KB \\cdot KC = KF \\cdot KE$.
\\end{enumEX}""" % (ab, ac, tikz))

        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Xét $\\Delta ABE$ và $\\Delta ACF$, ta có:\\\\
$\\widehat{AEB} = \\widehat{AFC} = 90^\\circ$ (do $BE \\perp AC$, $CF \\perp AB$);\\\\
$\\widehat{A}$ là góc chung.\\\\
Vậy $\\Delta ABE \\sim \\Delta ACF$ (g.g), suy ra $\\dfrac{AE}{AF} = \\dfrac{AB}{AC}$, hay $AE \\cdot AC = AF \\cdot AB$.\\\\
Xét $\\Delta AEF$ và $\\Delta ABC$, ta có:\\\\
$\\dfrac{AE}{AB} = \\dfrac{AF}{AC}$ (từ $AE \\cdot AC = AF \\cdot AB$) và $\\widehat{A}$ là góc chung.\\\\
Vậy $\\Delta AEF \\sim \\Delta ABC$ (c.g.c).
\\item Vì $\\Delta AEF \\sim \\Delta ABC$ (chứng minh trên) nên $\\widehat{AEF} = \\widehat{ABC}$.\\\\
Mặt khác, $\\widehat{AEF} + \\widehat{CEF} = 180^\\circ$ (hai góc kề bù) và $\\widehat{ABC} + \\widehat{KBF} = 180^\\circ$ (hai góc kề bù).\\\\
Suy ra $\\widehat{KBF} = \\widehat{KEC}$.\\\\
Xét $\\Delta KBF$ và $\\Delta KEC$, ta có:\\\\
$\\widehat{K}$ là góc chung;\\\\
$\\widehat{KBF} = \\widehat{KEC}$ (chứng minh trên).\\\\
Vậy $\\Delta KBF \\sim \\Delta KEC$ (g.g), suy ra $\\dfrac{KB}{KE} = \\dfrac{KF}{KC}$, hay $KB \\cdot KC = KF \\cdot KE$.
\\end{enumEX}""" % ())

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
     
    return content
