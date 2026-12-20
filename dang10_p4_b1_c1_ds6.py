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


def bt_dang10_p4_b1_c1_ds6(self):
    P = random.choice([12, 16, 18, 24])
    K_list = []
    for a in range(1, 10):
        if P % a == 0:
            b = P // a
            if b < 10:
                K_list.append(10 * a + b)
    K_chan = [v for v in K_list if v % 2 == 0]

    noidungcauhoi = (
        """Gọi $K$ là tập hợp các số tự nhiên có hai chữ số mà tích của hai chữ số đó bằng $%s$.
\\begin{enumEX}[a)]{1}
\\item Hãy mô tả tập hợp $K$ bằng cách liệt kê các phần tử và cho biết $K$ có bao nhiêu phần tử.
\\item Gọi $E$ là tập hợp các số tự nhiên chẵn. Viết tập hợp $K \\cap E$ gồm các số chẵn thuộc tập hợp $K$.
\\end{enumEX}"""
        % str(P)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Phân tích số $%s$ thành tích của hai chữ số (từ $1$ đến $9$), ta liệt kê được tất cả các số có hai chữ số thỏa mãn đề bài là:\\\\
$K = \\{%s\\}$.\\\\
Vậy tập hợp $K$ có $%s$ phần tử.
\\item Trong tập hợp $K$, các số tự nhiên chẵn (tận cùng bằng chữ số chẵn) lập thành tập hợp giao:\\\\
$K \\cap E = \\{%s\\}$ (gồm $%s$ phần tử).
\\end{enumEX}"""
        % (str(P), '; '.join(str(v) for v in K_list), str(len(K_list)),
           '; '.join(str(v) for v in K_chan), str(len(K_chan)))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
