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
def bt_dang4_p4_b3_c1_ds6(self):
    a_val = random.randint(15, 35)
    c_val = a_val + random.choice([4, 5, 6])
    mid_vals = list(range(a_val + 1, c_val))
    mid_str = "; ".join(str(v) for v in mid_vals)
    diff_ac = c_val - a_val

    tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[->, line width=1pt] (0,0)--(7.5,0);
\\draw[line width=1pt] (0,-0.12)--(0,0.12);
\\fill (0,0) circle (1pt) node[below=4pt] {$0$} node[above=4pt] {$O$};
\\coordinate (A) at (2,0);
\\coordinate (B) at (4.2,0);
\\coordinate (C) at (6.2,0);
\\fill (A) circle (1.5pt) node[above=4pt] {$a$};
\\fill (B) circle (1.5pt) node[above=4pt] {$b$};
\\fill (C) circle (1.5pt) node[above=4pt] {$c$};
\\end{tikzpicture}
\\end{center}"""

    noidungcauhoi = (
        """Cho ba số tự nhiên $a, b, c$ được biểu diễn trên tia số gốc $O$ như hình vẽ sau (trong đó điểm $b$ nằm giữa hai điểm $a$ và $c$): %s
\\begin{enumEX}[a)]{1}
\\item Dùng kí hiệu "$<$" để mô tả thứ tự của ba số $a, b, c$. Trên tia số, điểm nào nằm bên trái điểm $b$, điểm nào nằm bên phải điểm $b$?
\\item Biết $a = %s$ và $c = %s$. Hãy liệt kê tất cả các số tự nhiên $b$ có thể có và cho biết số tự nhiên nào nằm chính giữa $a$ và $c$ (nếu có).
\\end{enumEX}"""
        % (tikz, str(a_val), str(c_val))
    )

    if diff_ac % 2 == 0:
        center_val = (a_val + c_val) // 2
        center_text = "Số tự nhiên nằm chính giữa $%s$ và $%s$ là $\\dfrac{%s + %s}{2} = %s$ (cách đều hai số $%s$ và $%s$ là $%s$ đơn vị)." % (
            str(a_val), str(c_val), str(a_val), str(c_val), str(center_val), str(a_val), str(c_val), str(diff_ac // 2)
        )
    else:
        center_text = "Vì $%s - %s = %s$ là số lẻ nên không có số tự nhiên nào nằm chính giữa (cách đều) hai số $%s$ và $%s$." % (
            str(c_val), str(a_val), str(diff_ac), str(a_val), str(c_val)
        )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Quan sát tia số gốc $O$, ta thấy điểm $a$ nằm gần gốc $O$ nhất nên $a$ là số nhỏ nhất; điểm $b$ nằm giữa $a$ và $c$.\\
Do đó thứ tự của ba số là $a < b < c$.\\
Trên tia số nằm ngang, điểm $a$ nằm bên trái điểm $b$ và điểm $c$ nằm bên phải điểm $b$.
\\item Với $a = %s$ và $c = %s$, điều kiện $a < b < c$ trở thành $%s < b < %s$.\\
Vì $b \\in \\mathbb{N}$ nên các giá trị có thể của $b$ là: $%s$.\\
%s
\\end{enumEX}"""
        % (str(a_val), str(c_val), str(a_val), str(c_val), mid_str, center_text)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
