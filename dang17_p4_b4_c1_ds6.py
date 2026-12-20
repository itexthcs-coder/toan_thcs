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

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

def bt_dang17_p4_b4_c1_ds6(self):
    ab = random.randint(24, 48)
    bc = random.randint(18, 36)
    cd = random.randint(22, 45)
    ad = ab + bc + cd
    di_ve = 2 * ad

    tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[line width=1pt] (0,0)--(2.5,1.1)--(5.2,0.3)--(7.5,1.2);
\\fill (0,0) circle (1.5pt) node[below left] {$A$};
\\fill (2.5,1.1) circle (1.5pt) node[above] {$B$};
\\fill (5.2,0.3) circle (1.5pt) node[below] {$C$};
\\fill (7.5,1.2) circle (1.5pt) node[above right] {$D$};
\\end{tikzpicture}
\\end{center}"""

    noidungcauhoi = (
        """Một xe tải giao hàng xuất phát từ kho $A$, đi qua các điểm giao hàng $B, C$ rồi đến $D$ theo tuyến đường như sơ đồ: %s Biết tổng quãng đường từ $A$ đến $D$ dài $%s\\text{ km}$, trong đó đoạn $AB$ dài $%s\\text{ km}$ và đoạn $CD$ dài $%s\\text{ km}$.
\\begin{enumEX}[a)]{1}
\\item Tính độ dài đoạn đường $BC$.
\\item Sau khi giao hàng ở $D$, xe tải quay trở về kho $A$ theo đúng tuyến đường cũ nhưng có ghé qua $B$ thêm một lần. Tính tổng quãng đường xe tải đã đi được cả lượt đi lẫn lượt về từ $A$ đến $D$ rồi về $A$.
\\end{enumEX}"""
        % (tikz, str(ad), str(ab), str(cd))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Tổng độ dài hai đoạn $AB$ và $CD$ là: $%s + %s = %s\\text{ (km)}$.\\\\
Độ dài đoạn đường $BC$ là: $%s - %s = %s\\text{ (km)}$.
\\item Cả lượt đi từ $A$ đến $D$ dài $%s\\text{ km}$ và lượt về từ $D$ về $A$ cũng dài $%s\\text{ km}$.\\\\
Vậy tổng quãng đường xe tải đã đi cả hai lượt là: $%s + %s = %s\\text{ (km)}$.
\\end{enumEX}"""
        % (ab, cd, ab + cd, ad, ab + cd, bc, ad, ad, ad, ad, di_ve)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
