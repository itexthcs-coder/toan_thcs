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
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def bt_dang1_p4_b2_c10_hh7(self):
    triples = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15)]
    k = random.choice([1, 2])
    a, b, c = random.choice(triples)
    a, b, c = a * k, b * k, c * k
    h = random.randint(8, 16)
    chu_vi = a + b + c
    sxq = chu_vi * h
    tong_canh = 2 * chu_vi + 3 * h

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0.6,0);\n"
        "\\coordinate (B) at (0,1.2);\n"
        "\\coordinate (C) at (2.8,0.8);\n"
        "\\coordinate (A1) at (0.6,2.8);\n"
        "\\coordinate (B1) at (0,4.0);\n"
        "\\coordinate (C1) at (2.8,3.6);\n"
        "\\draw[line width=1pt] (B)--(A)--(C)--(C1)--(B1)--cycle (B)--(B1) (A)--(A1) (A1)--(B1)--(C1)--cycle;\n"
        "\\draw[line width=1pt, dashed] (B)--(C);\n"
        "\\fill (A) circle (1pt) node[below] {$A$};\n"
        "\\fill (B) circle (1pt) node[left] {$B$};\n"
        "\\fill (C) circle (1pt) node[right] {$C$};\n"
        "\\fill (A1) circle (1pt) node[below right] {$A'$};\n"
        "\\fill (B1) circle (1pt) node[above left] {$B'$};\n"
        "\\fill (C1) circle (1pt) node[above right] {$C'$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        """Cho hình lăng trụ đứng tam giác $ABC.A'B'C'$ (như hình vẽ), biết độ dài ba cạnh của mặt đáy là $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$, $BC = %s\\text{ cm}$ và chiều cao $AA' = %s\\text{ cm}$.
%s
\\begin{enumEX}[a)]{1}
\\item Hãy kể tên tất cả các đỉnh, cạnh đáy, cạnh bên, mặt đáy và mặt bên của hình lăng trụ đứng tam giác $ABC.A'B'C'$.
\\item Tính tổng độ dài tất cả các cạnh và diện tích xung quanh của hình lăng trụ đứng đó.
\\end{enumEX}"""
        % (str(a), str(b), str(c), str(h), tikz)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Các yếu tố của hình lăng trụ đứng tam giác $ABC.A'B'C'$ gồm:
\\begin{itemize}
\\item Các đỉnh ($6$ đỉnh): $A, B, C, A', B', C'$.
\\item Các cạnh đáy ($6$ cạnh): $AB, BC, CA, A'B', B'C', C'A'$.
\\item Các cạnh bên ($3$ cạnh song song và bằng nhau): $AA', BB', CC'$.
\\item Hai mặt đáy song song và bằng nhau: tam giác $ABC$ và tam giác $A'B'C'$.
\\item Ba mặt bên là các hình chữ nhật: $ABB'A'$, $BCC'B'$, $ACC'A'$.
\\end{itemize}
\\item Vì $ABC.A'B'C'$ là hình lăng trụ đứng tam giác nên hai đáy có chu vi bằng nhau và ba cạnh bên bằng nhau cùng bằng $%s\\text{ cm}$.\\\\
Chu vi một mặt đáy là: $C = AB + AC + BC = %s + %s + %s = %s\\text{ (cm)}$.\\\\
Tổng độ dài tất cả $9$ cạnh của hình lăng trụ đứng là:\\\\
$T = 2 \\cdot C + 3 \\cdot AA' = 2 \\cdot %s + 3 \\cdot %s = %s + %s = %s\\text{ (cm)}$.\\\\
Diện tích xung quanh của hình lăng trụ đứng là:\\\\
$S_{\\text{xq}} = C \\cdot h = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.
\\end{enumEX}"""
        % (str(h), str(a), str(b), str(c), str(chu_vi), str(chu_vi), str(h), str(2 * chu_vi), str(3 * h), str(tong_canh), str(chu_vi), str(h), str(sxq))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
