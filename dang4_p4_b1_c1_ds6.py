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


def bt_dang4_p4_b1_c1_ds6(self):
    k = random.choice([3, 4, 5])
    m1 = random.randint(2, 5)
    m2 = m1 + random.randint(7, 12)
    dau = k * m1
    cuoi = k * m2
    cnt = m2 - m1 + 1
    tong = Fraction((dau + cuoi) * cnt, 2)

    noidungcauhoi = (
        """Cho tập hợp $P = \\{%s; %s; %s; \\dots; %s\\}$ gồm các số tự nhiên liên tiếp chia hết cho $%s$.
\\begin{enumEX}[a)]{1}
\\item Hãy mô tả tập hợp $P$ bằng cách nêu dấu hiệu đặc trưng cho các phần tử của nó.
\\item Tính số phần tử của tập hợp $P$ và tính tổng tất cả các phần tử của $P$.
\\end{enumEX}"""
        % (str(dau), str(dau + k), str(dau + 2 * k), str(cuoi), str(k))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Các phần tử của $P$ là những số tự nhiên chia hết cho $%s$ và nằm trong đoạn từ $%s$ đến $%s$.\\\\
Vậy ta mô tả tập hợp $P$ bằng cách nêu dấu hiệu đặc trưng là:\\\\
$P = \\{x \\in \\mathbb{N} \\mid %s \\le x \\le %s \\text{ và } x \\text{ chia hết cho } %s\\}$\\\\
(hoặc $P = \\{x \\in \\mathbb{N} \\mid %s < x < %s \\text{ và } x \\text{ chia hết cho } %s\\}$).
\\item Số phần tử của tập hợp $P$ là:\\\\
$(%s - %s) : %s + 1 = %s$ (phần tử).\\\\
Tổng tất cả các phần tử của tập hợp $P$ là:\\\\
$S = \\dfrac{(%s + %s) \\cdot %s}{2} = %s$.
\\end{enumEX}"""
        % (str(k), str(dau), str(cuoi),
           str(dau), str(cuoi), str(k),
           str(dau - 1), str(cuoi + 1), str(k),
           str(cuoi), str(dau), str(k), str(cnt),
           str(dau), str(cuoi), str(cnt), fmt_num(tong))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
