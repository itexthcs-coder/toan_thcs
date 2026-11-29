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

def bt_dang1_p4_b2_c9_hh8(self):
    # Dạng 1: Kết hợp trường hợp đồng dạng c.c.c và tính chất góc ngoài tam giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = randint(2, 4)
        ab = 9 * k
        ac = 12 * k
        bc = 15 * k
        bd = 16 * k
        cd = 20 * k

        tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (B) at (0,0);
\\coordinate (A) at (-1.5,1.8);
\\coordinate (D) at (2.8,-3.36);
\\coordinate (C) at (2.4,1.2);
\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(D)--(C);
\\fill (A) circle (1pt) node[above left] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\fill (D) circle (1pt) node[below] {$D$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Cho tam giác $ABC$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$, $BC = %s\\text{ cm}$. Trên tia đối của tia $BA$ lấy điểm $D$ sao cho $BD = %s\\text{ cm}$ (biết $CD = %s\\text{ cm}$). %s
\\begin{enumEX}[a)]{1}
\\item Chứng minh rằng $\\Delta ABC \\sim \\Delta CBD$.
\\item Chứng minh rằng tia $BC$ là tia phân giác của $\\widehat{ACD}$.
\\end{enumEX}""" % (ab, ac, bc, bd, cd, tikz))

        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Xét $\\Delta ABC$ và $\\Delta CBD$, ta có tỉ số các cạnh tương ứng:\\
$\\dfrac{AB}{CB} = \\dfrac{%s}{%s} = \\dfrac{3}{5}$; $\\dfrac{AC}{CD} = \\dfrac{%s}{%s} = \\dfrac{3}{5}$; $\\dfrac{BC}{BD} = \\dfrac{%s}{%s} = \\dfrac{3}{5}$.\\
Suy ra $\\dfrac{AB}{CB} = \\dfrac{AC}{CD} = \\dfrac{BC}{BD} = \\dfrac{3}{5}$.\\
Vậy $\\Delta ABC \\sim \\Delta CBD$ (c.c.c).
\\item Vì $\\Delta ABC \\sim \\Delta CBD$ (chứng minh trên) nên các góc tương ứng bằng nhau, suy ra $\\widehat{ABC} = \\widehat{CBD}$ và $\\widehat{ACB} = \\widehat{CDB}$.\\
Mặt khác, $\\widehat{ABC}$ là góc ngoài tại đỉnh $B$ của $\\Delta BCD$ nên $\\widehat{ABC} = \\widehat{BCD} + \\widehat{CDB}$.\\
Suy ra $\\widehat{CBD} = \\widehat{BCD} + \\widehat{ACB}$. Kết hợp với tổng ba góc trong hai tam giác $\\Delta ABC$ và $\\Delta CBD$, ta có $\\widehat{BAC} = \\widehat{BCD}$, từ đó $\\widehat{ACB} = 180^\\circ - \\widehat{ABC} - \\widehat{BAC} = 180^\\circ - \\widehat{CBD} - \\widehat{BCD} = \\widehat{BCD}$.\\
Vậy tia $BC$ nằm giữa hai tia $CA, CD$ và $\\widehat{ACB} = \\widehat{BCD}$, nên tia $BC$ là tia phân giác của $\\widehat{ACD}$.
\\end{enumEX}""" % (ab, bc, ac, cd, bc, bd))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    print(content)
    return content
