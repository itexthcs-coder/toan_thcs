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


def bt_dang15_p4_b1_c1_ds6(self):
    a = random.randint(2, 7)
    cnt = random.randint(4, 6)
    b = a + cnt + 1
    d = random.randint(3, 8)
    A_list = list(range(a + 1, b))
    B_list = [x + d for x in A_list]
    sA = sum(A_list)
    sB = sum(B_list)
    hieu = sB - sA

    noidungcauhoi = (
        """Cho tập hợp $A = \\{x \\in \\mathbb{N} \\mid %s < x < %s\\}$. Gọi $B$ là tập hợp nhận được bằng cách cộng mỗi phần tử của tập hợp $A$ thêm $%s$ đơn vị.
\\begin{enumEX}[a)]{1}
\\item Hãy viết cả hai tập hợp $A$ và $B$ dưới dạng liệt kê phần tử, sau đó mô tả tập hợp $B$ bằng cách nêu dấu hiệu đặc trưng.
\\item Tính tổng các phần tử của mỗi tập hợp $A$ và $B$, từ đó tìm hiệu giữa tổng các phần tử của $B$ và tổng các phần tử của $A$ (nêu cách tính nhanh hiệu này).
\\end{enumEX}"""
        % (str(a), str(b), str(d))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Liệt kê tập hợp $A$: $A = \\{%s\\}$ (có $%s$ phần tử).\\\\
Cộng mỗi phần tử của $A$ thêm $%s$ đơn vị, ta được $B = \\{%s\\}$.\\\\
Mô tả tập hợp $B$ bằng dấu hiệu đặc trưng: $B = \\{x \\in \\mathbb{N} \\mid %s < x < %s\\}$ (hoặc $%s \\le x \\le %s$).
\\item Tổng các phần tử của $A$ là: $S_A = %s = %s$.\\\\
Tổng các phần tử của $B$ là: $S_B = %s = %s$.\\\\
Hiệu cần tìm là: $S_B - S_A = %s - %s = %s$.\\\\
(Cách tính nhanh: Tập hợp $A$ có $%s$ phần tử và mỗi phần tử khi sang $B$ đều tăng thêm $%s$ đơn vị, nên tổng tăng thêm đúng bằng $%s \\cdot %s = %s$).
\\end{enumEX}"""
        % ('; '.join(str(v) for v in A_list), str(cnt),
           str(d), '; '.join(str(v) for v in B_list),
           str(a + d), str(b + d), str(B_list[0]), str(B_list[-1]),
           ' + '.join(str(v) for v in A_list), str(sA),
           ' + '.join(str(v) for v in B_list), str(sB),
           str(sB), str(sA), str(hieu),
           str(cnt), str(d), str(cnt), str(d), str(hieu))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
