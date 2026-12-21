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

def bt_dang12_p4_b3_c3_ds6(self):
    m = random.randint(20, 45)
    a = random.randint(7, 11)
    b = random.randint(2, 5)
    t_elems = list(range(-a + 1, -b + 1))
    t_sum = sum(t_elems)
    t_count = len(t_elems)

    noidungcauhoi = (
        "Cho hai tập hợp số nguyên:\\\\"
        "$S = \\{x \\in \\mathbb{Z} \\mid -%s \\le x \\le %s\\}$ và $T = \\{x \\in \\mathbb{Z} \\mid -%s < x \\le -%s\\}$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Giải thích cách tính nhanh tổng tất cả các phần tử của tập hợp $S$ bằng $0$ mà không cần cộng từng số hạng từ đầu đến cuối.\n"
        "\\item Hãy liệt kê các phần tử của tập hợp $T$, tính tổng $B$ của các phần tử thuộc $T$, rồi tính hiệu giữa tổng của $S$ và tổng của $T$.\n"
        "\\end{enumEX}"
        % (m, m, a, b)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tập hợp $S$ gồm số $0$ và $%s$ cặp số nguyên đối nhau là $(-1; 1), (-2; 2), \\dots, (-%s; %s)$.\\\\"
        "Áp dụng tính chất giao hoán, kết hợp và quy tắc nhóm ngoặc từng cặp số đối, mỗi cặp có tổng bằng $0$, nên tổng tất cả các phần tử của $S$ bằng $0$.\n"
        "\\item Tập hợp $T$ gồm $%s$ phần tử: $T = \\{%s\\}$.\\\\"
        "Tổng các phần tử của $T$ là:\\\\"
        "$B = %s = %s$.\\\\"
        "Hiệu giữa tổng của $S$ và tổng của $T$ là: $0 - (%s) = %s$."
        "\n\\end{enumEX}"
        % (m, m, m,
           t_count, "; ".join(str(v) for v in t_elems),
           " + ".join(fmt_p(v) for v in t_elems), t_sum,
           t_sum, -t_sum)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
