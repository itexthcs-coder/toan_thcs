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

def bt_dang15_p4_b2_c9_hh8(self):
    # Dạng 15: Kết hợp trường hợp c.c.c (định lí Pytago đảo) và g.g
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = randint(1, 3)
        ab = 6 * k
        ac = 8 * k
        bc = 10 * k
        bm = Fraction(36 * k, 10)
        cm = bc - bm
        mn = Fraction(3, 4) * cm
        nc = Fraction(5, 4) * cm
        pm = Fraction(4, 3) * bm
        np = pm - mn

        tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (B) at (0,0);
\\coordinate (C) at (6.0,0);
\\coordinate (A) at (1.4,2.52);
\\coordinate (M) at (2.16,0);
\\coordinate (N) at (3.31,1.47);
\\coordinate (P) at (2.16,3.89);
\\draw[line width=1pt] (B)--(C)--(A)--cycle (M)--(P)--(A);
\\fill (A) circle (1pt) node[above left] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\fill (M) circle (1pt) node[below] {$M$};
\\fill (N) circle (1pt) node[above right] {$N$};
\\fill (P) circle (1pt) node[above] {$P$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Cho tam giác $ABC$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$, $BC = %s\\text{ cm}$. Trên cạnh $BC$ lấy điểm $M$ sao cho $BM = %s\\text{ cm}$. Qua $M$ kẻ đường thẳng vuông góc với $BC$ cắt $AC$ tại $N$ và cắt tia $BA$ tại $P$. %s
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta ABC$ vuông tại $A$ và $\\Delta CMN \\sim \\Delta CAB$.
\\item Tính độ dài các đoạn thẳng $MN, NC$ và $NP$.
\\end{enumEX}""" % (ab, ac, bc, fmt_num(bm), tikz))

        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Ta có $AB^2 + AC^2 = %s^2 + %s^2 = %s + %s = %s$ và $BC^2 = %s^2 = %s$.\\\\
Suy ra $AB^2 + AC^2 = BC^2$, theo định lí Pythagore đảo thì $\\Delta ABC$ vuông tại $A$.\\\\
Xét $\\Delta CMN$ và $\\Delta CAB$, ta có:\\\\
$\\widehat{CMN} = \\widehat{CAB} = 90^\\circ$;\\\\
$\\widehat{C}$ là góc chung.\\\\
Vậy $\\Delta CMN \\sim \\Delta CAB$ (g.g).
\\item Ta có $CM = BC - BM = %s - %s = %s\\text{ (cm)}$.\\\\
Vì $\\Delta CMN \\sim \\Delta CAB$ (chứng minh trên) nên $\\dfrac{CM}{CA} = \\dfrac{MN}{AB} = \\dfrac{NC}{BC}$.\\\\
Thay số: $\\dfrac{%s}{%s} = \\dfrac{MN}{%s} = \\dfrac{NC}{%s} = \\dfrac{4}{5}$.\\\\
Suy ra $MN = \\dfrac{4}{5} \\cdot %s = %s\\text{ (cm)}$ và $NC = \\dfrac{4}{5} \\cdot %s = %s\\text{ (cm)}$.\\\\
Xét $\\Delta BMP$ và $\\Delta BAC$, ta có $\\widehat{BMP} = \\widehat{BAC} = 90^\\circ$ và $\\widehat{B}$ là góc chung, nên $\\Delta BMP \\sim \\Delta BAC$ (g.g).\\\\
Suy ra $\\dfrac{BM}{BA} = \\dfrac{MP}{AC} \\Rightarrow MP = \\dfrac{BM \\cdot AC}{BA} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (cm)}$.\\\\
Vì điểm $N$ nằm giữa $M$ và $P$ nên $NP = MP - MN = %s - %s = %s\\text{ (cm)}$.\\\\
Bảng tổng hợp độ dài các đoạn thẳng:\\\\
\\begin{center}
\\begin{tabular}{|c|c|c|c|c|}
\\hline
Đoạn thẳng & $CM$ & $MN$ & $NC$ & $NP$ \\\\
\\hline
Độ dài ($\\text{cm}$) & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
\\end{enumEX}""" % (ab, ac, ab*ab, ac*ac, bc*bc, bc, bc*bc, bc, fmt_num(bm), fmt_num(cm), fmt_num(cm), ac, ab, bc, ab, fmt_num(mn), bc, fmt_num(nc), fmt_num(bm), ac, ab, fmt_num(pm), fmt_num(pm), fmt_num(mn), fmt_num(np), fmt_num(cm), fmt_num(mn), fmt_num(nc), fmt_num(np)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
     
    return content
