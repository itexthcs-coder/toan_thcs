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

def fmt_p(n):
    if n < 0:
        return "(%s)" % n
    return str(n)

def bt_dang11_p4_b4_c3_ds6(self):
    k = random.choice([1, 2])
    b1, b2, b3, b4 = -1, k, -k, -1
    r2_1, r2_2, r2_3 = -k, -k * k, k
    r1_1, r1_2 = k**3, -(k**3)
    top = -(k**6)
    tot_all = (b1 + b2 + b3 + b4) + (r2_1 + r2_2 + r2_3) + (r1_1 + r1_2) + top

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt] (0,0) rectangle (1.2,0.8) node[midway] {$-1$};\n"
        "\\draw[line width=1pt] (1.2,0) rectangle (2.4,0.8) node[midway] {$a$};\n"
        "\\draw[line width=1pt] (2.4,0) rectangle (3.6,0.8) node[midway] {$b$};\n"
        "\\draw[line width=1pt] (3.6,0) rectangle (4.8,0.8) node[midway] {$-1$};\n"
        "\\draw[line width=1pt] (0.6,0.8) rectangle (1.8,1.6) node[midway] {$%s$};\n"
        "\\draw[line width=1pt] (1.8,0.8) rectangle (3.0,1.6) node[midway] {$c$};\n"
        "\\draw[line width=1pt] (3.0,0.8) rectangle (4.2,1.6) node[midway] {$%s$};\n"
        "\\draw[line width=1pt] (1.2,1.6) rectangle (2.4,2.4) node[midway] {$d$};\n"
        "\\draw[line width=1pt] (2.4,1.6) rectangle (3.6,2.4) node[midway] {$e$};\n"
        "\\draw[line width=1pt] (1.8,2.4) rectangle (3.0,3.2) node[midway] {$g$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
        % (r2_1, r2_3)
    )

    noidungcauhoi = (
        "Cho tháp số $4$ tầng dưới đây, biết số trong mỗi ô ở hàng trên bằng tích hai số trong hai ô kề với nó ở hàng ngay dưới:\n"
        + tikz +
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tìm giá trị các số nguyên thay cho các chữ cái $a, b, c, d, e, g$.\n"
        "\\item Tính tổng tất cả $10$ số trong tháp sau khi đã điền đầy đủ.\n"
        "\\end{enumEX}"
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính từ tầng dưới lên tầng trên:\\\\"
        "- Từ $(-1) \\cdot a = %s \\Rightarrow a = %s$; từ $b \\cdot (-1) = %s \\Rightarrow b = %s$.\\\\"
        "- Ô ở hàng thứ hai: $c = a \\cdot b = %s \\cdot (%s) = %s$.\\\\"
        "- Hai ô ở hàng thứ ba: $d = (%s) \\cdot (%s) = %s$ và $e = (%s) \\cdot %s = %s$.\\\\"
        "- Đỉnh tháp: $g = d \\cdot e = %s \\cdot (%s) = %s$.\n"
        "\\item Tổng tất cả $10$ số trong tháp (ghép các cặp số đối ở từng hàng):\\\\"
        "Hàng đáy: $(-1) + %s + (%s) + (-1) = -2$;\\\\"
        "Hàng hai: $(-%s) + (%s) + %s = %s$;\\\\"
        "Hàng ba: $%s + (%s) = 0$; đỉnh tháp: $%s$.\\\\"
        "Vậy tổng của cả $10$ số trong tháp là: $(-2) + (%s) + 0 + (%s) = %s$."
        "\n\\end{enumEX}"
        % (r2_1, b2, r2_3, b3, b2, b3, r2_2,
           r2_1, r2_2, r1_1, r2_2, r2_3, r1_2,
           r1_1, r1_2, top,
           b2, b3, k, r2_2, k, r2_2, r1_1, r1_2, top, r2_2, top, tot_all)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
