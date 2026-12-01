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

def bt_dang8_p4_b2_c9_hh8(self):
    # Dạng 8: Kẻ đường phụ trên tia đối tạo góc bằng nhau để áp dụng g.g
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        pairs = [(4, 6, 5), (6, 9, Fraction(15, 2)), (8, 12, 10), (10, 15, Fraction(25, 2)), (12, 18, 15)]
        ab, ac, bc = random.choice(pairs)
        ad = 2 * ab

        tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (B) at (0,0);
\\coordinate (C) at (4.5,0);
\\coordinate (A) at (1.2,2.4);
\\coordinate (D) at (-1.2,-2.4);
\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(D)--(C);
\\fill (A) circle (1pt) node[above] {$A$};
\\fill (B) circle (1pt) node[left] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\fill (D) circle (1pt) node[below] {$D$};
\\end{tikzpicture}
\\end{center}"""

        noidungcauhoi = ("""Cho tam giác $ABC$ có $\\widehat{ABC} = 2\\widehat{ACB}$, biết $AB = %s\\text{ cm}$ và $AC = %s\\text{ cm}$. Trên tia đối của tia $BA$ lấy điểm $D$ sao cho $BD = BA$. %s
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta ABC \\sim \\Delta ACD$.
\\item Tính độ dài cạnh $BC$.
\\end{enumEX}""" % (ab, ac, tikz))

        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Vì $BD = BA$ nên $\\Delta BCD$ cân tại $B$, suy ra $\\widehat{BDC} = \\widehat{BCD}$.\\\\
Mặt khác, $\\widehat{ABC}$ là góc ngoài tại đỉnh $B$ của $\\Delta BCD$ nên $\\widehat{ABC} = \\widehat{BDC} + \\widehat{BCD} = 2\\widehat{BDC}$.\\\\
Theo giả thiết, $\\widehat{ABC} = 2\\widehat{ACB}$, suy ra $2\\widehat{BDC} = 2\\widehat{ACB}$ hay $\\widehat{ADC} = \\widehat{ACB}$.\\\\
Xét $\\Delta ABC$ và $\\Delta ACD$, ta có:\\\\
$\\widehat{A}$ là góc chung;\\\\
$\\widehat{ACB} = \\widehat{ADC}$ (chứng minh trên).\\\\
Vậy $\\Delta ABC \\sim \\Delta ACD$ (g.g).
\\item Ta có $AD = AB + BD = 2AB = 2 \\cdot %s = %s\\text{ (cm)}$.\\\\
Kẻ tia phân giác $BE$ của $\\widehat{ABC}$ ($E \\in AC$), khi đó $\\widehat{ABE} = \\widehat{EBC} = \\widehat{ACB}$.\\\\
Suy ra $\\Delta EBC$ cân tại $E$ ($EB = EC$) và $\\Delta AEB \\sim \\Delta ABC$ (g.g).\\\\
Từ $\\Delta AEB \\sim \\Delta ABC$ suy ra $\\dfrac{AE}{AB} = \\dfrac{AB}{AC} \\Rightarrow AE = \\dfrac{AB^2}{AC}$ và $\\dfrac{EB}{BC} = \\dfrac{AB}{AC}$.\\\\
Mà $EB = EC = AC - AE = AC - \\dfrac{AB^2}{AC} = \\dfrac{AC^2 - AB^2}{AC}$.\\\\
Thay vào tỉ số trên ta được $\\dfrac{AC^2 - AB^2}{AC \\cdot BC} = \\dfrac{AB}{AC} \\Rightarrow BC = \\dfrac{AC^2 - AB^2}{AB}$.\\\\
Thay $AB = %s\\text{ cm}$ và $AC = %s\\text{ cm}$ vào biểu thức trên:\\\\
$BC = \\dfrac{%s^2 - %s^2}{%s} = \\dfrac{%s - %s}{%s} = %s\\text{ (cm)}$.
\\end{enumEX}""" % (ab, ad, ab, ac, ac, ab, ab, ac*ac, ab*ab, ab, fmt_num(bc)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
     
    return content
