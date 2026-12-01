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

def bt_dang5_p4_b2_c9_hh8(self):
    # Dạng 5: Khai thác tính chất đường phân giác kết hợp đồng dạng g.g
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bc = randint(6, 15)
        ab_val = (Decimal(str(bc)) * (Decimal(1) + Decimal(5).sqrt()) / Decimal(2)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        ab_str = fmt_num(ab_val)

        tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (B) at (0,0);
\\coordinate (C) at (2.4,0);
\\coordinate (A) at (1.2,3.69);
\\coordinate (D) at (1.66,2.28);
\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(D);
\\fill (A) circle (1pt) node[above] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\fill (D) circle (1pt) node[right] {$D$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Cho tam giác $ABC$ cân tại $A$ có $\\widehat{A} = 36^\\circ$ và cạnh đáy $BC = %s\\text{ cm}$. Tia phân giác của góc $B$ cắt cạnh $AC$ tại $D$. %s
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta BCD \\sim \\Delta ABC$.
\\item Tính độ dài cạnh bên $AB$ (làm tròn kết quả đến chữ số thập phân thứ hai).
\\end{enumEX}""" % (bc, tikz))

        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Vì $\\Delta ABC$ cân tại $A$ và $\\widehat{A} = 36^\\circ$ nên $\\widehat{ABC} = \\widehat{ACB} = \\dfrac{180^\\circ - 36^\\circ}{2} = 72^\\circ$.\\\\
Vì $BD$ là tia phân giác của $\\widehat{ABC}$ nên $\\widehat{ABD} = \\widehat{DBC} = \\dfrac{72^\\circ}{2} = 36^\\circ$.\\\\
Xét $\\Delta BCD$ và $\\Delta ABC$, ta có:\\\\
$\\widehat{C}$ là góc chung;\\\\
$\\widehat{DBC} = \\widehat{BAC} = 36^\\circ$.\\\\
Vậy $\\Delta BCD \\sim \\Delta ABC$ (g.g).
\\item Trong $\\Delta ABD$ có $\\widehat{ABD} = \\widehat{BAD} = 36^\\circ$ nên $\\Delta ABD$ cân tại $D$, suy ra $AD = BD$.\\\\
Trong $\\Delta BCD$ có $\\widehat{BDC} = 180^\\circ - \\widehat{DBC} - \\widehat{BCD} = 180^\\circ - 36^\\circ - 72^\\circ = 72^\\circ = \\widehat{BCD}$, nên $\\Delta BCD$ cân tại $B$, suy ra $BD = BC = %s\\text{ cm}$. Do đó $AD = %s\\text{ cm}$.\\\\
Đặt $AB = AC = x$ ($x > %s$). Khi đó $DC = AC - AD = x - %s$.\\\\
Vì $\\Delta BCD \\sim \\Delta ABC$ nên $\\dfrac{BC}{AB} = \\dfrac{DC}{BC}$, hay $\\dfrac{%s}{x} = \\dfrac{x - %s}{%s}$.\\\\
Suy ra $x^2 - %sx - %s = 0$. Giải phương trình với $x > 0$ ta được:\\\\
$x = \\dfrac{%s + \\sqrt{%s^2 + 4 \\cdot %s}}{2} = \\dfrac{%s(1 + \\sqrt{5})}{2} \\approx %s\\text{ (cm)}$.\\\\
Vậy $AB \\approx %s\\text{ cm}$.
\\end{enumEX}""" % (bc, bc, bc, bc, bc, bc, bc, bc, bc*bc, bc, bc, bc*bc, bc, ab_str, ab_str))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
     
    return content
