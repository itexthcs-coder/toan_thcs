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


def bt_dang11_p4_b1_c1_ds6(self):
    d1, d2, d3 = sorted(random.sample([1, 2, 3, 4, 5, 6, 7, 8, 9], 3))
    num_rep = '%s%s%s%s' % (d1, d2, d1, d3)
    n_limit = random.randint(4, 6)
    a3 = random.randint(3, 6)
    b3 = a3 + 4

    A_wrong = '%s; %s; %s; %s' % (d1, d2, d1, d3)
    A_right = '%s; %s; %s' % (d1, d2, d3)
    B_wrong = '; '.join(str(v) for v in range(0, n_limit + 1))
    B_right = '; '.join(str(v) for v in range(1, n_limit + 1))
    C_wrong = '; '.join(str(v) for v in range(a3, b3 + 1))
    C_right = '; '.join(str(v) for v in range(a3 + 1, b3))

    noidungcauhoi = (
        """Khi viết các tập hợp bằng cách liệt kê phần tử, bạn Minh đã viết như sau:
\\begin{itemize}
\\item Tập hợp $A$ các chữ số của số $%s$: $A = \\{%s\\}$.
\\item Tập hợp $B = \\{x \\in \\mathbb{N}^* \\mid x \\le %s\\}$: $B = \\{%s\\}$.
\\item Tập hợp $C = \\{x \\in \\mathbb{N} \\mid %s < x < %s\\}$: $C = \\{%s\\}$.
\\end{itemize}
\\begin{enumEX}[a)]{1}
\\item Hãy chỉ ra lỗi sai trong mỗi cách viết của bạn Minh.
\\item Viết lại đúng dạng liệt kê của cả ba tập hợp $A$, $B$, $C$.
\\end{enumEX}"""
        % (num_rep, A_wrong, str(n_limit), B_wrong, str(a3), str(b3), C_wrong)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Các lỗi sai của bạn Minh ở từng tập hợp là:
\\begin{itemize}
\\item Ở tập $A$: Viết lặp lại phần tử $%s$ hai lần (vi phạm quy tắc mỗi phần tử chỉ liệt kê một lần).
\\item Ở tập $B$: Điều kiện là $x \\in \\mathbb{N}^*$ nên $x \\neq 0$, nhưng bạn Minh lại viết thêm số $0$ vào tập $B$.
\\item Ở tập $C$: Điều kiện là $%s < x < %s$ (lớn hơn hẳn $%s$ và nhỏ hơn hẳn $%s$), nhưng bạn Minh lại lấy cả hai đầu mút $%s$ và $%s$.
\\end{itemize}
\\item Sửa lại đúng cho cả ba tập hợp:
\\begin{itemize}
\\item $A = \\{%s\\}$.
\\item $B = \\{%s\\}$.
\\item $C = \\{%s\\}$.
\\end{itemize}
\\end{enumEX}"""
        % (str(d1), str(a3), str(b3), str(a3), str(b3), str(a3), str(b3),
           A_right, B_right, C_right)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
