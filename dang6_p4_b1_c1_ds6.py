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


def bt_dang6_p4_b1_c1_ds6(self):
    # Chứa 0, một chữ số chẵn hoặc 5 để luôn có phần tử thỏa mãn!
    a = random.choice([2, 4, 6, 8])
    b = 5
    digits_sorted = sorted([0, a, b])
    S_list = sorted([
        100 * a + 10 * b + 0,
        100 * a + 10 * 0 + b,
        100 * b + 10 * a + 0,
        100 * b + 10 * 0 + a,
    ])
    C_chan = [v for v in S_list if v % 2 == 0]
    D_div5 = [v for v in S_list if v % 5 == 0]
    both = [v for v in C_chan if v in D_div5]

    noidungcauhoi = (
        """Từ ba chữ số $%s; %s; %s$, lập tập hợp $S$ gồm tất cả các số tự nhiên có ba chữ số khác nhau.
\\begin{enumEX}[a)]{1}
\\item Viết tập hợp $S$ bằng cách liệt kê các phần tử và cho biết $S$ có bao nhiêu phần tử.
\\item Gọi $E$ là tập hợp các số chẵn thuộc $S$ và $F$ là tập hợp các số thuộc $S$ chia hết cho $5$. Hãy liệt kê các phần tử của $E$, $F$ và giao $E \\cap F$.
\\end{enumEX}"""
        % (str(digits_sorted[0]), str(digits_sorted[1]), str(digits_sorted[2]))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Vì chữ số hàng trăm phải khác $0$ nên chữ số hàng trăm chỉ có thể chọn $%s$ hoặc $%s$. Ta lập được tập hợp:\\\\
$S = \\{%s\\}$.\\\\
Vậy tập hợp $S$ có đúng $4$ phần tử.
\\item Trong tập hợp $S$:
\\begin{itemize}
\\item Các số chẵn (có chữ số tận cùng là $0$ hoặc $%s$) tạo thành tập hợp $E = \\{%s\\}$.
\\item Các số chia hết cho $5$ (có chữ số tận cùng là $0$ hoặc $5$) tạo thành tập hợp $F = \\{%s\\}$.
\\item Giao của hai tập hợp là các số vừa chẵn vừa chia hết cho $5$ (tức tận cùng bằng $0$): $E \\cap F = \\{%s\\}$.
\\end{itemize}
\\end{enumEX}"""
        % (str(a), str(b), '; '.join(str(v) for v in S_list),
           str(a), '; '.join(str(v) for v in C_chan),
           '; '.join(str(v) for v in D_div5),
           '; '.join(str(v) for v in both))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
