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


def bt_dang13_p4_b1_c1_ds6(self):
    k = random.choice([2, 3, 5])
    a = random.randint(4, 10)
    b = a + 10
    B_list = list(range(a, b + 1))
    # A gồm một số phần tử trong B (có cả chia hết cho k và không chia hết cho k) và 2 phần tử ngoài B
    muls_in_B = [x for x in B_list if x % k == 0]
    non_muls_in_B = [x for x in B_list if x % k != 0]
    picked_mul = muls_in_B[:2]
    picked_non = random.sample(non_muls_in_B, 2)
    out_A = [a - 2, b + 3]
    A_list = sorted(picked_mul + picked_non + out_A)
    AB_list = sorted(picked_mul + picked_non)
    ABC_list = sorted(picked_mul)

    noidungcauhoi = (
        """Cho ba tập hợp sau:
\\begin{itemize}
\\item $A = \\{%s\\}$;
\\item $B = \\{x \\in \\mathbb{N} \\mid %s \\le x \\le %s\\}$;
\\item $C = \\{x \\in \\mathbb{N} \\mid x \\text{ chia hết cho } %s\\}$.
\\end{itemize}
\\begin{enumEX}[a)]{1}
\\item Viết tập hợp $B$ dưới dạng liệt kê các phần tử và tìm tập hợp $M = A \\cap B$.
\\item Tìm tất cả các phần tử đồng thời thuộc cả ba tập hợp $A$, $B$ và $C$.
\\end{enumEX}"""
        % ('; '.join(str(v) for v in A_list), str(a), str(b), str(k))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Tập hợp $B$ viết dưới dạng liệt kê là:\\\\
$B = \\{%s\\}$.\\\\
So sánh $A$ và $B$, các phần tử vừa thuộc $A$ vừa thuộc $B$ lập thành tập hợp:\\\\
$M = A \\cap B = \\{%s\\}$.
\\item Các phần tử đồng thời thuộc cả ba tập $A, B, C$ là các phần tử thuộc $M = A \\cap B$ và chia hết cho $%s$.\\\\
Kiểm tra các phần tử của $M$: các số $%s, %s$ chia hết cho $%s$, còn $%s, %s$ không chia hết cho $%s$.\\\\
Vậy tập hợp các phần tử đồng thời thuộc cả ba tập hợp $A, B, C$ là $\\{%s\\}$.
\\end{enumEX}"""
        % ('; '.join(str(v) for v in B_list),
           '; '.join(str(v) for v in AB_list),
           str(k),
           str(ABC_list[0]), str(ABC_list[1]), str(k), str(picked_non[0]), str(picked_non[1]), str(k),
           '; '.join(str(v) for v in ABC_list))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
