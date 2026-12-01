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

def bt_dang13_p4_b2_c9_hh8(self):
    # Dạng 13: Hình vuông và góc 45 độ cắt đường chéo BD
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ef = randint(4, 12)

        tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,3.6);
\\coordinate (B) at (3.6,3.6);
\\coordinate (C) at (3.6,0);
\\coordinate (D) at (0,0);
\\coordinate (E) at (3.6,2.1);
\\coordinate (F) at (1.5,0);
\\coordinate (M) at (intersection of A--E and B--D);
\\coordinate (N) at (intersection of A--F and B--D);
\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(E)--(F)--cycle (B)--(D);
\\fill (A) circle (1pt) node[above left] {$A$};
\\fill (B) circle (1pt) node[above right] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\fill (D) circle (1pt) node[below left] {$D$};
\\fill (E) circle (1pt) node[right] {$E$};
\\fill (F) circle (1pt) node[below] {$F$};
\\fill (M) circle (1pt) node[above left] {$M$};
\\fill (N) circle (1pt) node[above left] {$N$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Cho hình vuông $ABCD$. Trên cạnh $BC$ lấy điểm $E$, trên cạnh $CD$ lấy điểm $F$ sao cho $\\widehat{EAF} = 45^\\circ$. Đường chéo $BD$ cắt $AE$ và $AF$ lần lượt tại $M$ và $N$. %s
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta ABM \\sim \\Delta AFE$.
\\item Chứng minh $\\Delta AMN \\sim \\Delta AFE$ và tính độ dài đoạn thẳng $MN$ biết $EF = %s\\text{ cm}$.
\\end{enumEX}""" % (tikz, ef))

        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Trên tia đối của tia $DC$ lấy điểm $K$ sao cho $DK = BE$.\\\\
Vì $ABCD$ là hình vuông nên $AB = AD$, $\\widehat{ABE} = \\widehat{ADK} = 90^\\circ$, suy ra $\\Delta ABE = \\Delta ADK$ (c.g.c).\\\\
Do đó $AE = AK$ và $\\widehat{BAE} = \\widehat{DAK}$.\\\\
Ta có $\\widehat{KAF} = \\widehat{DAK} + \\widehat{DAF} = \\widehat{BAE} + \\widehat{DAF} = 90^\\circ - \\widehat{EAF} = 90^\\circ - 45^\\circ = 45^\\circ = \\widehat{EAF}$.\\\\
Suy ra $\\Delta AEF = \\Delta AKF$ (c.g.c), do đó $\\widehat{AFE} = \\widehat{AFK}$.\\\\
Trong $\\Delta ADF$ vuông tại $D$, ta có $\\widehat{AFK} = 90^\\circ + \\widehat{DAF} = 90^\\circ + (45^\\circ - \\widehat{BAE}) = 135^\\circ - \\widehat{BAE}$.\\\\
Mặt khác, trong $\\Delta ABM$ có $\\widehat{ABM} = 45^\\circ$ (tính chất đường chéo hình vuông) nên $\\widehat{AMB} = 180^\\circ - 45^\\circ - \\widehat{BAE} = 135^\\circ - \\widehat{BAE}$.\\\\
Suy ra $\\widehat{AMB} = \\widehat{AFE}$.\\\\
Xét $\\Delta ABM$ và $\\Delta AFE$, ta có $\\widehat{ABM} = \\widehat{FAE} = 45^\\circ$ và $\\widehat{AMB} = \\widehat{AFE}$.\\\\
Vậy $\\Delta ABM \\sim \\Delta AFE$ (g.g).
\\item Chứng minh hoàn toàn tương tự câu a), ta có $\\Delta ADN \\sim \\Delta AEF$ (g.g), suy ra $\\dfrac{AN}{AE} = \\dfrac{AD}{AF}$.\\\\
Mặt khác, xét $\\Delta ABN$ và $\\Delta AFD$ có $\\widehat{ABN} = \\widehat{ADF} = 45^\\circ$ và $\\widehat{BAN} = 45^\\circ + \\widehat{BAE} = 90^\\circ - \\widehat{DAF} = \\widehat{AFD}$, nên $\\Delta ABN \\sim \\Delta AFD$ (g.g), suy ra $\\dfrac{AN}{AF} = \\dfrac{AB}{BD} = \\dfrac{1}{\\sqrt{2}}$.\\\\
Tương tự $\\Delta ADM \\sim \\Delta AEB$ (g.g) suy ra $\\dfrac{AM}{AE} = \\dfrac{AD}{BD} = \\dfrac{1}{\\sqrt{2}}$.\\\\
Xét $\\Delta AMN$ và $\\Delta AFE$, ta có $\\widehat{MAN} = \\widehat{FAE} = 45^\\circ$ và $\\dfrac{AM}{AF} = \\dfrac{AN}{AE} = \\dfrac{1}{\\sqrt{2}}$.\\\\
Vậy $\\Delta AMN \\sim \\Delta AFE$ (c.g.c) theo tỉ số đồng dạng $k = \\dfrac{1}{\\sqrt{2}}$.\\\\
Do đó $MN = \\dfrac{EF}{\\sqrt{2}} = \\dfrac{%s}{\\sqrt{2}} = \\dfrac{%s\\sqrt{2}}{2}\\text{ cm}$.
\\end{enumEX}""" % (ef, ef))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
     
    return content
