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

def bt_dang7_p4_b2_c9_hh8(self):
    # Dạng 7: Hình thang và đoạn thẳng đi qua giao điểm hai đường chéo song song với hai đáy
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        pairs = [(6, 12), (8, 24), (10, 15), (12, 36), (15, 30), (9, 18)]
        ab, cd = random.choice(pairs)
        om = Fraction(ab * cd, ab + cd)
        mn = 2 * om

        tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (D) at (0,0);
\\coordinate (C) at (5.4,0);
\\coordinate (A) at (1.2,2.7);
\\coordinate (B) at (3.6,2.7);
\\coordinate (O) at (intersection of A--C and B--D);
\\coordinate (M) at (0.72,1.62);
\\coordinate (N) at (4.32,1.62);
\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C) (B)--(D) (M)--(N);
\\fill (A) circle (1pt) node[above left] {$A$};
\\fill (B) circle (1pt) node[above right] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\fill (D) circle (1pt) node[below left] {$D$};
\\fill (O) circle (1pt) node[above] {$O$};
\\fill (M) circle (1pt) node[left] {$M$};
\\fill (N) circle (1pt) node[right] {$N$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Cho hình thang $ABCD$ ($AB // CD$) có $AB = %s\\text{ cm}$, $CD = %s\\text{ cm}$. Gọi $O$ là giao điểm của hai đường chéo $AC$ và $BD$. Qua $O$ kẻ đường thẳng song song với hai đáy cắt $AD$ tại $M$ và cắt $BC$ tại $N$. %s
\\begin{enumEX}[a)]{1}
\\item Chứng minh $OM = ON$.
\\item Tính độ dài đoạn thẳng $MN$.
\\end{enumEX}""" % (ab, cd, tikz))

        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Xét $\\Delta ADC$ có $OM // DC$, suy ra $\\Delta AOM \\sim \\Delta ACD$ (g.g), do đó $\\dfrac{OM}{DC} = \\dfrac{AO}{AC}$ (1).\\\\
Xét $\\Delta BDC$ có $ON // DC$, suy ra $\\Delta BON \\sim \\Delta BDC$ (g.g), do đó $\\dfrac{ON}{DC} = \\dfrac{BO}{BD}$ (2).\\\\
Mặt khác, vì $AB // CD$ nên $\\Delta OAB \\sim \\Delta OCD$ (g.g), suy ra $\\dfrac{OA}{OC} = \\dfrac{OB}{OD}$.\\\\
Áp dụng tính chất của tỉ lệ thức, ta có $\\dfrac{OA}{OA + OC} = \\dfrac{OB}{OB + OD}$, hay $\\dfrac{AO}{AC} = \\dfrac{BO}{BD}$ (3).\\\\
Từ (1), (2) và (3) suy ra $\\dfrac{OM}{DC} = \\dfrac{ON}{DC}$, vậy $OM = ON$.
\\item Xét $\\Delta DAB$ có $OM // AB$, suy ra $\\Delta DOM \\sim \\Delta DBA$ (g.g), do đó $\\dfrac{OM}{AB} = \\dfrac{DO}{DB}$ (4).\\\\
Cộng vế theo vế của (1) và (4) (kết hợp $\\dfrac{AO}{AC} = \\dfrac{BO}{BD}$), ta được:\\\\
$\\dfrac{OM}{DC} + \\dfrac{OM}{AB} = \\dfrac{BO}{BD} + \\dfrac{DO}{BD} = \\dfrac{BO + DO}{BD} = 1$.\\\\
Thay $AB = %s\\text{ cm}$ và $CD = %s\\text{ cm}$ vào hệ thức trên:\\\\
$OM \\left(\\dfrac{1}{%s} + \\dfrac{1}{%s}\\right) = 1 \\Rightarrow OM = \\dfrac{%s \\cdot %s}{%s + %s} = %s\\text{ (cm)}$.\\\\
Vì $O$ nằm giữa $M$ và $N$ nên $MN = OM + ON = 2OM = %s\\text{ cm}$.
\\end{enumEX}""" % (ab, cd, cd, ab, ab, cd, ab, cd, fmt_num(om), fmt_num(mn)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
     
    return content
