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

def bt_dang4_p4_b2_c10_hh7(self):
    # Tam giác cân đáy AB = 2*half_a, hai cạnh bên AC=BC=b_can, đường cao CK = h_tam
    triples = [(3, 4, 5), (6, 8, 10), (5, 12, 13)]
    half_a, h_tam, b_can = random.choice(triples)
    a = 2 * half_a
    L = random.randint(10, 20)
    chu_vi = a + 2 * b_can
    sxq = chu_vi * L
    s_day = Fraction(a * h_tam, 2)
    stp = sxq + 2 * s_day
    v = s_day * L

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0,0);\n"
        "\\coordinate (B) at (2.8,0);\n"
        "\\coordinate (C) at (1.4,1.6);\n"
        "\\coordinate (K) at (1.4,0);\n"
        "\\coordinate (A1) at (3.6,1.2);\n"
        "\\coordinate (B1) at (6.4,1.2);\n"
        "\\coordinate (C1) at (5.0,2.8);\n"
        "\\draw[line width=1pt] (A)--(B)--(B1)--(C1)--(C)--cycle (B)--(C) (C)--(C1);\n"
        "\\draw[line width=1pt, dashed] (A)--(A1)--(B1) (A1)--(C1) (C)--(K);\n"
        "\\fill (A) circle (1pt) node[below left] {$A$};\n"
        "\\fill (B) circle (1pt) node[below right] {$B$};\n"
        "\\fill (C) circle (1pt) node[above] {$C$};\n"
        "\\fill (K) circle (1pt) node[below] {$H$};\n"
        "\\fill (A1) circle (1pt) node[above left] {$A'$};\n"
        "\\fill (B1) circle (1pt) node[right] {$B'$};\n"
        "\\fill (C1) circle (1pt) node[above right] {$C'$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        """Một khối gỗ dạng hình lăng trụ đứng tam giác $ABC.A'B'C'$ được đặt nằm ngang trên mặt bàn sao cho mặt chữ nhật $ABB'A'$ tiếp xúc với mặt bàn (như hình vẽ). Biết tam giác $ABC$ cân tại $C$ có $AB = %s\\text{ cm}$, $AC = BC = %s\\text{ cm}$, đường cao $CH = %s\\text{ cm}$ và cạnh bên $BB' = %s\\text{ cm}$.
%s
\\begin{enumEX}[a)]{1}
\\item Khi khối gỗ đặt ở vị trí nằm ngang như hình vẽ, hãy cho biết hai mặt đáy và chiều cao của hình lăng trụ đứng là gì? Độ dài chiều cao đó bằng bao nhiêu?
\\item Tính diện tích toàn phần và thể tích của khối gỗ hình lăng trụ đứng trên.
\\end{enumEX}"""
        % (str(a), str(b_can), str(h_tam), str(L), tikz)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Dù khối gỗ được đặt nằm ngang trên mặt bên $ABB'A'$, bản chất hình học của hình lăng trụ đứng vẫn không đổi:\\\\
Hai mặt đáy là hai tam giác song song và bằng nhau: $\\Delta ABC$ và $\\Delta A'B'C'$.\\\\
Chiều cao của hình lăng trụ đứng là độ dài một cạnh bên (không phải đường cao $CH$ của tam giác đáy), tức là độ dài các đoạn $AA' = BB' = CC' = %s\\text{ cm}$.
\\item Chu vi tam giác đáy $ABC$ là: $C = AB + AC + BC = %s + %s + %s = %s\\text{ (cm)}$.\\\\
Diện tích xung quanh của khối gỗ là: $S_{\\text{xq}} = C \\cdot BB' = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Diện tích một mặt đáy $ABC$ là: $S_{\\text{đáy}} = \\dfrac{1}{2} \\cdot AB \\cdot CH = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Diện tích toàn phần của khối gỗ là: $S_{\\text{tp}} = S_{\\text{xq}} + 2 S_{\\text{đáy}} = %s + 2 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Thể tích của khối gỗ là: $V = S_{\\text{đáy}} \\cdot BB' = %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.
\\end{enumEX}"""
        % (str(L), str(a), str(b_can), str(b_can), str(chu_vi),
           str(chu_vi), str(L), str(sxq),
           str(a), str(h_tam), fmt_num(s_day),
           str(sxq), fmt_num(s_day), fmt_num(stp),
           fmt_num(s_day), str(L), fmt_num(v))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
