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


def bt_dang12_p4_b1_c1_ds6(self):
    a, b, c = sorted(random.sample([1, 2, 3, 4, 5, 6, 7, 8, 9], 3))
    N_str = '%s%s%s%s%s' % (a, b, c, b, a)
    E_list = sorted([10 * x + y for x in (a, b, c) for y in (a, b, c) if x != y])
    tong_E = sum(E_list)
    thuong_11 = tong_E // 11

    noidungcauhoi = (
        """Cho số tự nhiên $N = %s$.
\\begin{enumEX}[a)]{1}
\\item Viết tập hợp $D$ các chữ số của số $N$ và tập hợp $E$ gồm các số tự nhiên có hai chữ số khác nhau lập từ các phần tử của tập $D$.
\\item Tính tổng tất cả các phần tử của tập hợp $E$ và chứng minh rằng tổng đó chia hết cho $11$.
\\end{enumEX}"""
        % N_str
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Mỗi chữ số chỉ viết một lần nên tập hợp các chữ số của $N = %s$ là $D = \\{%s; %s; %s\\}$.\\\\
Từ $3$ chữ số khác nhau $%s, %s, %s$, ta lập được tập hợp $E$ gồm $6$ số có hai chữ số khác nhau là:\\\\
$E = \\{%s\\}$.
\\item Tổng tất cả các phần tử của tập hợp $E$ là:\\\\
$S = %s = %s$.\\\\
Vì $%s = 11 \\cdot %s$ nên tổng tất cả các phần tử của $E$ chia hết cho $11$.\\\\
(Ngoài ra, ta cũng thấy mỗi chữ số $%s, %s, %s$ xuất hiện đúng $2$ lần ở hàng chục và $2$ lần ở hàng đơn vị, nên $S = 22 \\cdot (%s + %s + %s)$ luôn chia hết cho $11$).
\\end{enumEX}"""
        % (N_str, str(a), str(b), str(c),
           str(a), str(b), str(c), '; '.join(str(v) for v in E_list),
           ' + '.join(str(v) for v in E_list), str(tong_E),
           str(tong_E), str(thuong_11),
           str(a), str(b), str(c), str(a), str(b), str(c))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
