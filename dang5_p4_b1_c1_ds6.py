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


def bt_dang5_p4_b1_c1_ds6(self):
    p, q = random.choice([(2, 3), (2, 5), (3, 4), (3, 5)])
    pq = p * q
    a = 1
    b = pq * 3 + 2
    U_list = [x for x in range(a, b + 1) if x % p == 0]
    V_list = [x for x in range(a, b + 1) if x % q == 0]
    C_list = [x for x in range(a, b + 1) if x % pq == 0]

    noidungcauhoi = (
        """Cho hai tập hợp $U = \\{x \\in \\mathbb{N}^* \\mid x \\le %s \\text{ và } x \\text{ chia hết cho } %s\\}$ và $V = \\{x \\in \\mathbb{N}^* \\mid x \\le %s \\text{ và } x \\text{ chia hết cho } %s\\}$.
\\begin{enumEX}[a)]{1}
\\item Viết hai tập hợp $U$ và $V$ bằng cách liệt kê các phần tử.
\\item Tìm tập hợp $C = U \\cap V$ gồm các phần tử chung của $U$ và $V$. Có nhận xét gì về tính chất chia hết của các phần tử trong $C$?
\\end{enumEX}"""
        % (str(b), str(p), str(b), str(q))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Các số tự nhiên khác $0$ và không vượt quá $%s$ chia hết cho $%s$ lập thành tập:\\\\
$U = \\{%s\\}$.\\\\
Các số tự nhiên khác $0$ và không vượt quá $%s$ chia hết cho $%s$ lập thành tập:\\\\
$V = \\{%s\\}$.
\\item Đối chiếu hai tập hợp $U$ và $V$, các phần tử chung lập thành tập hợp:\\\\
$C = U \\cap V = \\{%s\\}$.\\\\
Nhận xét: Mọi phần tử của tập hợp $C$ đều chia hết cho $%s \\cdot %s = %s$ (vì một số vừa chia hết cho $%s$ vừa chia hết cho $%s$, mà $%s$ và $%s$ nguyên tố cùng nhau nên số đó chia hết cho $%s$).
\\end{enumEX}"""
        % (str(b), str(p), '; '.join(str(v) for v in U_list),
           str(b), str(q), '; '.join(str(v) for v in V_list),
           '; '.join(str(v) for v in C_list),
           str(p), str(q), str(pq), str(p), str(q), str(p), str(q), str(pq))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
