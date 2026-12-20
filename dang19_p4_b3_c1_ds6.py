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
def bt_dang19_p4_b3_c1_ds6(self):
    a = random.randint(4, 9)
    gap = random.choice([6, 8, 10])
    b = a + gap
    N = b + random.randint(5, 12)
    k_add = random.randint(4, 8)
    between_cnt = b - a - 1
    c_pos = (a + b) // 2
    after_c = (N + k_add) - c_pos
    between_list = "; ".join(str(v) for v in range(a + 1, b))

    tikz = """\\begin{center}
\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[->, line width=1pt] (0,0)--(8.5,0);
\\draw[line width=1pt] (0,-0.12)--(0,0.12);
\\fill (0,0) circle (1pt) node[above=4pt] {Quầy vé ($0$)};
\\fill (2.0,0) circle (1.5pt) node[above=4pt] {An ($%s$)};
\\fill (4.5,0) circle (1.5pt) node[above=4pt] {Cường};
\\fill (7.0,0) circle (1.5pt) node[above=4pt] {Bình ($%s$)};
\\end{tikzpicture}
\\end{center}""" % (str(a), str(b))

    noidungcauhoi = (
        """Tại quầy bán vé sân vận động, có $%s$ người xếp hàng một và được đánh số thứ tự $1; 2; 3; \\dots; %s$ kể từ người đầu tiên sát quầy vé. Bạn An đứng ở vị trí thứ $%s$, bạn Bình đứng ở vị trí thứ $%s$ như sơ đồ minh họa: %s
\\begin{enumEX}[a)]{1}
\\item Viết tập hợp $T$ các số thứ tự của những người đứng sau An và đứng trước Bình bằng hai cách (chỉ ra tính chất đặc trưng và liệt kê các phần tử), rồi cho biết có bao nhiêu người đứng giữa An và Bình.
\\item Có thêm $%s$ người đến xếp tiếp vào cuối hàng. Bạn Cường đứng ở vị trí chính giữa (cách đều) An và Bình. Hỏi Cường đứng ở vị trí thứ mấy và lúc này có bao nhiêu người đứng sau Cường trong hàng?
\\end{enumEX}"""
        % (str(N), str(N), str(a), str(b), tikz, str(k_add))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Những người đứng sau An (vị trí $%s$) và đứng trước Bình (vị trí $%s$) có số thứ tự $x$ thỏa mãn $%s < x < %s$.\\
- Chỉ ra tính chất đặc trưng: $T = \\{x \\in \\mathbb{N}^* \\mid %s < x < %s\\}$ (hoặc $%s \\le x \\le %s$).\\
- Liệt kê các phần tử: $T = \\{%s\\}$.\\
Số người đứng giữa An và Bình là: $%s - %s - 1 = %s$ (người).
\\item Vị trí chính giữa (cách đều) An và Bình là vị trí thứ: $\\dfrac{%s + %s}{2} = %s$.\\
Khi có thêm $%s$ người xếp vào cuối hàng, tổng số người trong hàng là: $%s + %s = %s$ (người).\\
Vậy lúc này số người đứng sau bạn Cường (từ vị trí $%s$ đến $%s$) là: $%s - %s = %s$ (người).
\\end{enumEX}"""
        % (
            str(a), str(b), str(a), str(b),
            str(a), str(b), str(a + 1), str(b - 1),
            between_list,
            str(b), str(a), str(between_cnt),
            str(a), str(b), str(c_pos),
            str(k_add), str(N), str(k_add), str(N + k_add),
            str(c_pos + 1), str(N + k_add), str(N + k_add), str(c_pos), str(after_c),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
