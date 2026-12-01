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

def bt_dang2_p4_b2_c9_hh8(self):
    # Dạng 2: Ứng dụng trường hợp đồng dạng c.g.c và đường trung tuyến tương ứng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = randint(1, 3)
        oa = 4 * k
        oc = 3 * k
        ob = 9 * k
        od = 12 * k

        tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (O) at (0,0);
\\coordinate (A) at (1.5,1.2);
\\coordinate (B) at (4.5,3.6);
\\coordinate (C) at (1.8,-0.6);
\\coordinate (D) at (5.4,-1.8);
\\coordinate (M) at ($(A)!0.5!(D)$);
\\coordinate (N) at ($(B)!0.5!(C)$);
\\draw[line width=1pt] (O)--(B) (O)--(D) (A)--(D) (B)--(C) (O)--(M) (O)--(N);
\\fill (O) circle (1pt) node[left] {$O$};
\\fill (A) circle (1pt) node[above left] {$A$};
\\fill (B) circle (1pt) node[above] {$B$};
\\fill (C) circle (1pt) node[below] {$C$};
\\fill (D) circle (1pt) node[below right] {$D$};
\\fill (M) circle (1pt) node[above right] {$M$};
\\fill (N) circle (1pt) node[below left] {$N$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Cho góc nhọn $xOy$. Trên tia $Ox$ lấy hai điểm $A, B$ sao cho $OA = %s\\text{ cm}$, $OB = %s\\text{ cm}$. Trên tia $Oy$ lấy hai điểm $C, D$ sao cho $OC = %s\\text{ cm}$, $OD = %s\\text{ cm}$. %s
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta OAD \\sim \\Delta OCB$.
\\item Gọi $M, N$ lần lượt là trung điểm của $AD$ và $BC$. Chứng minh $\\widehat{OMA} = \\widehat{ONC}$.
\\end{enumEX}""" % (oa, ob, oc, od, tikz))

        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Xét $\\Delta OAD$ và $\\Delta OCB$, ta có:\\\\
$\\widehat{O}$ là góc chung;\\\\
$\\dfrac{OA}{OC} = \\dfrac{%s}{%s} = \\dfrac{4}{3}$ và $\\dfrac{OD}{OB} = \\dfrac{%s}{%s} = \\dfrac{4}{3}$, suy ra $\\dfrac{OA}{OC} = \\dfrac{OD}{OB}$.\\\\
Vậy $\\Delta OAD \\sim \\Delta OCB$ (c.g.c).
\\item Vì $\\Delta OAD \\sim \\Delta OCB$ (chứng minh trên) nên $\\widehat{OAD} = \\widehat{OCB}$ và $\\dfrac{OA}{OC} = \\dfrac{AD}{CB}$.\\\\
Do $M, N$ lần lượt là trung điểm của $AD$ và $BC$ nên $AM = \\dfrac{1}{2}AD$ và $CN = \\dfrac{1}{2}CB$, suy ra $\\dfrac{AM}{CN} = \\dfrac{AD}{CB} = \\dfrac{OA}{OC}$.\\\\
Xét $\\Delta OAM$ và $\\Delta OCN$, ta có:\\\\
$\\dfrac{OA}{OC} = \\dfrac{AM}{CN}$ (chứng minh trên) và $\\widehat{OAM} = \\widehat{OCN}$ (chứng minh trên).\\\\
Vậy $\\Delta OAM \\sim \\Delta OCN$ (c.g.c), suy ra $\\widehat{OMA} = \\widehat{ONC}$ (hai góc tương ứng).
\\end{enumEX}""" % (oa, oc, od, ob))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
     
    return content
