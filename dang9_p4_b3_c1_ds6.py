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
def bt_dang9_p4_b3_c1_ds6(self):
    step = random.choice([2, 3, 4, 5])
    posA, posB, posC = 2, 4, 7
    valA, valB, valC = posA * step, posB * step, posC * step
    k_right = random.randint(2, 3)
    r_left = random.randint(1, 2)
    valD = valC + k_right * step
    valE = valB - r_left * step
    sumAB = valA + valB
    if valD > sumAB:
        cmp_DE = ">"
        cmp_text = "lớn hơn"
    elif valD < sumAB:
        cmp_DE = "<"
        cmp_text = "nhỏ hơn"
    else:
        cmp_DE = "="
        cmp_text = "bằng"

    tikz = """\\begin{center}
\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[->, line width=1pt] (0,0)--(9.8,0);
\\foreach \\i in {0,1,...,9} {
    \\draw[line width=1pt] (\\i,-0.12)--(\\i,0.12);
}
\\fill (0,0) circle (1pt) node[below=4pt] {$0$} node[above=4pt] {$O$};
\\node[below=4pt] at (1,0) {$%s$};
\\fill (2,0) circle (1.5pt) node[above=4pt] {$A$};
\\fill (4,0) circle (1.5pt) node[above=4pt] {$B$};
\\fill (7,0) circle (1.5pt) node[above=4pt] {$C$};
\\end{tikzpicture}
\\end{center}""" % (str(step))

    noidungcauhoi = (
        """Quan sát tia số gốc $O$ được chia thành các khoảng bằng nhau như hình vẽ dưới đây: %s
\\begin{enumEX}[a)]{1}
\\item Xác định các số tự nhiên được biểu diễn bởi các điểm $A, B, C$ trên tia số và cho biết điểm nào nằm giữa hai điểm còn lại.
\\item Biết điểm $D$ nằm bên phải điểm $C$ và cách $C$ đúng $%s$ đơn vị; điểm $E$ nằm bên trái điểm $B$ và cách $B$ đúng $%s$ đơn vị. Tìm các số biểu diễn bởi điểm $D, E$ và so sánh $D$ với tổng $A + B$.
\\end{enumEX}"""
        % (tikz, str(k_right * step), str(r_left * step))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Trên tia số, khoảng cách từ $O$ đến vạch đầu tiên là $%s$ đơn vị, nên mỗi vạch chia liên tiếp ứng với $%s$ đơn vị.\\
- Điểm $A$ ở vạch thứ $2$ nên biểu diễn số $2 \\cdot %s = %s$.\\
- Điểm $B$ ở vạch thứ $4$ nên biểu diễn số $4 \\cdot %s = %s$.\\
- Điểm $C$ ở vạch thứ $7$ nên biểu diễn số $7 \\cdot %s = %s$.\\
Vì $%s < %s < %s$ nên điểm $B$ nằm giữa hai điểm $A$ và $C$.
\\item Điểm $D$ nằm bên phải $C$ và cách $C$ một khoảng $%s$ đơn vị nên số biểu diễn bởi $D$ là: $%s + %s = %s$.\\
Điểm $E$ nằm bên trái $B$ và cách $B$ một khoảng $%s$ đơn vị nên số biểu diễn bởi $E$ là: $%s - %s = %s$.\\
Ta có $A + B = %s + %s = %s$. Vì $%s %s %s$ nên giá trị tại $D$ %s tổng $A + B$.
\\end{enumEX}"""
        % (
            str(step), str(step),
            str(step), str(valA),
            str(step), str(valB),
            str(step), str(valC),
            str(valA), str(valB), str(valC),
            str(k_right * step), str(valC), str(k_right * step), str(valD),
            str(r_left * step), str(valB), str(r_left * step), str(valE),
            str(valA), str(valB), str(sumAB), str(valD), cmp_DE, str(sumAB), cmp_text,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
