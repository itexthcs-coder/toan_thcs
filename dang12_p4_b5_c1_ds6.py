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

def bt_dang12_p4_b5_c1_ds6(self):
    # abc = 5 * bc -> 100a + bc = 5*bc -> 4*bc = 100a -> bc = 25*a (a in {1, 2, 3}, solutions: 125, 250, 375)
    # Or abc = 9 * bc -> 8*bc = 100a -> 2*bc = 25a -> a even -> a in {2, 4, 6} -> bc in {25, 50, 75} -> 225, 450, 675!
    mode = random.choice([5, 9])
    if mode == 5:
        sols = [125, 250, 375]
        step_explain = (
            "$100a + \\overline{bc} = 5 \\cdot \\overline{bc} \\Rightarrow 100a = 4 \\cdot \\overline{bc} \\Rightarrow \\overline{bc} = 100a : 4 = 25a$.\\\\"
            "Vì $\\overline{bc}$ là số có hai chữ số ($10 \\le \\overline{bc} \\le 99$) và $1 \\le a \\le 9$ nên $25a \\le 99 \\Rightarrow a \\in \\{1; 2; 3\\}$.\\\\"
            "- Với $a = 1 \\Rightarrow \\overline{bc} = 25$, được số $125$.\\\\"
            "- Với $a = 2 \\Rightarrow \\overline{bc} = 50$, được số $250$.\\\\"
            "- Với $a = 3 \\Rightarrow \\overline{bc} = 75$, được số $375$."
        )
    else:
        sols = [225, 450, 675]
        step_explain = (
            "$100a + \\overline{bc} = 9 \\cdot \\overline{bc} \\Rightarrow 100a = 8 \\cdot \\overline{bc} \\Rightarrow 25a = 2 \\cdot \\overline{bc}$.\\\\"
            "Vì $2 \\cdot \\overline{bc}$ chẵn nên $25a$ chẵn, suy ra $a$ là chữ số chẵn khác $0$ ($a \\in \\{2; 4; 6; 8\\}$).\\\\"
            "Hơn nữa $\\overline{bc} = (25a) : 2 < 100 \\Rightarrow 25a < 200 \\Rightarrow a < 8$, nên $a \\in \\{2; 4; 6\\}$.\\\\"
            "- Với $a = 2 \\Rightarrow \\overline{bc} = 25$, được số $225$.\\\\"
            "- Với $a = 4 \\Rightarrow \\overline{bc} = 50$, được số $450$.\\\\"
            "- Với $a = 6 \\Rightarrow \\overline{bc} = 75$, được số $675$."
        )
    sols_str = "; ".join(str(v) for v in sols)
    tong_sols = sum(sols)

    noidungcauhoi = (
        """Tìm tất cả các số tự nhiên có ba chữ số $\\overline{abc}$ sao cho $\\overline{abc} = %s \\cdot \\overline{bc}$ (với $\\overline{bc}$ là số có hai chữ số tạo bởi hai chữ số cuối).
\\begin{enumEX}[a)]{1}
\\item Phân tích cấu tạo thập phân $\\overline{abc} = 100a + \\overline{bc}$ để tìm tất cả các số $\\overline{abc}$ thỏa mãn điều kiện bài toán.
\\item Tính tổng của tất cả các số tìm được ở câu a).
\\end{enumEX}"""
        % mode
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Ta có $\\overline{abc} = 100a + \\overline{bc}$ ($1 \\le a \\le 9$). Theo đề bài:\\\\
%s\\\\
Vậy các số cần tìm là: $%s$.
\\item Tổng của ba số tìm được là: $%s + %s + %s = %s$.
\\end{enumEX}"""
        % (step_explain, sols_str, sols[0], sols[1], sols[2], fmt_int_space(tong_sols))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
