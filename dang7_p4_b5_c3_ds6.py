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

def bt_dang7_p4_b5_c3_ds6(self):
    k = random.choice([4, 6, 8, 9])
    pos_d = [d for d in range(1, k + 1) if k % d == 0]
    pairs_str = "; ".join("(%s; -%s) \\text{ và } (-%s; %s)" % (d, d, d, d) for d in pos_d)

    noidungcauhoi = (
        "Xét bài toán về hai số nguyên khác $0$ là $a$ và $b$ thỏa mãn $a \\;\\vdots\\; b$ và $b \\;\\vdots\\; a$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Hãy chứng tỏ rằng nếu $a \\neq b$ thì bắt buộc $a$ và $b$ phải là hai số nguyên đối nhau ($b = -a$).\n"
        "\\item Áp dụng kết quả câu a), hãy liệt kê tất cả các cặp số nguyên khác nhau $(a; b)$ sao cho $a \\;\\vdots\\; b$, $b \\;\\vdots\\; a$ và $a$ là ước của $%s$.\n"
        "\\end{enumEX}"
        % k
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Vì $a \\;\\vdots\\; b$ và $b \\;\\vdots\\; a$ nên tồn tại các số nguyên $p, q$ sao cho $a = b \\cdot p$ và $b = a \\cdot q$.\\\\"
        "Thay vào ta được $a = a \\cdot q \\cdot p$, mà $a \\neq 0$ nên $p \\cdot q = 1$.\\\\"
        "Vì $p, q \\in \\mathbb{Z}$ nên chỉ có hai khả năng: $p = q = 1$ (khi đó $a = b$, loại vì đề cho $a \\neq b$) hoặc $p = q = -1$ (khi đó $a = -b$, tức hai số đối nhau).\n"
        "\\item Các ước nguyên dương của $%s$ là $%s$. Vì $a$ là ước của $%s$ và $b = -a$, nên các cặp $(a; b)$ thỏa mãn là:\\\\"
        "%s."
        "\n\\end{enumEX}"
        % (k, "; ".join(str(v) for v in pos_d), k, pairs_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
