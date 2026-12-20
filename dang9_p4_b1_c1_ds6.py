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


def bt_dang9_p4_b1_c1_ds6(self):
    n1 = random.randint(4, 6)
    n2 = random.randint(10, 20)
    k = random.choice([3, 4, 5])
    a3 = random.randint(10, 15)
    b3 = a3 + random.randint(3, 5)
    A_list = list(range(0, n1))
    C_list = list(range(a3 + 1, b3))

    noidungcauhoi = (
        """Cho bốn tập hợp sau:
\\begin{itemize}
\\item $A = \\{x \\in \\mathbb{N} \\mid x < %s\\}$;
\\item $B = \\{x \\in \\mathbb{N} \\mid x > %s\\}$;
\\item $C = \\{x \\in \\mathbb{N} \\mid %s < x < %s\\}$;
\\item $D = \\{x \\in \\mathbb{N}^* \\mid x \\text{ chia hết cho } %s\\}$.
\\end{itemize}
\\begin{enumEX}[a)]{1}
\\item Trong bốn tập hợp trên, tập hợp nào là tập hữu hạn, tập hợp nào là tập vô hạn? Giải thích.
\\item Viết các tập hợp hữu hạn dưới dạng liệt kê các phần tử và nêu số phần tử của mỗi tập hợp đó.
\\end{enumEX}"""
        % (str(n1), str(n2), str(a3), str(b3), str(k))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Phân loại các tập hợp:
\\begin{itemize}
\\item Các tập hợp $A$ và $C$ là \\textbf{tập hữu hạn} vì các số tự nhiên nhỏ hơn $%s$ hay nằm giữa $%s$ và $%s$ đều đếm được hết (có hữu hạn phần tử).
\\item Các tập hợp $B$ và $D$ là \\textbf{tập vô hạn} vì có vô số số tự nhiên lớn hơn $%s$ ($%s; %s; \\dots$) và vô số số tự nhiên khác $0$ chia hết cho $%s$ ($%s; %s; %s; \\dots$).
\\end{itemize}
\\item Viết liệt kê các tập hữu hạn:
\\begin{itemize}
\\item $A = \\{%s\\}$, có đúng $%s$ phần tử.
\\item $C = \\{%s\\}$, có đúng $%s$ phần tử.
\\end{itemize}
\\end{enumEX}"""
        % (str(n1), str(a3), str(b3),
           str(n2), str(n2 + 1), str(n2 + 2), str(k), str(k), str(2 * k), str(3 * k),
           '; '.join(str(v) for v in A_list), str(len(A_list)),
           '; '.join(str(v) for v in C_list), str(len(C_list)))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
