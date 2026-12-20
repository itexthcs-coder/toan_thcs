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


def bt_dang16_p4_b1_c1_ds6(self):
    half_cfg = random.choice([
        ('6 tháng đầu năm (từ Tháng 1 đến Tháng 6)', '\\text{Tháng } 1; \\text{Tháng } 3; \\text{Tháng } 5', '\\text{Tháng } 4; \\text{Tháng } 6', 3, 2, 93, 60),
        ('6 tháng cuối năm (từ Tháng 7 đến Tháng 12)', '\\text{Tháng } 7; \\text{Tháng } 8; \\text{Tháng } 10; \\text{Tháng } 12', '\\text{Tháng } 9; \\text{Tháng } 11', 4, 2, 124, 60),
    ])
    ten_nua, s_e, s_d, cnt_e, cnt_d, days_e, days_d = half_cfg
    tong_ngay = days_e + days_d

    noidungcauhoi = (
        """Trong năm dương lịch, gọi $D$ là tập hợp tên các tháng có đúng $30$ ngày, $E$ là tập hợp tên các tháng có đúng $31$ ngày và $H$ là tập hợp tên các tháng thuộc %s.
\\begin{enumEX}[a)]{1}
\\item Hãy viết hai tập hợp $D$ và $E$ bằng cách liệt kê các phần tử.
\\item Tìm hai tập hợp giao $D \\cap H$ và $E \\cap H$, từ đó tính tổng số ngày của tất cả các tháng vừa có $30$ hoặc $31$ ngày trong %s.
\\end{enumEX}"""
        % (ten_nua, ten_nua)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Trong một năm dương lịch:
\\begin{itemize}
\\item Tập hợp các tháng có $30$ ngày là: $D = \\{\\text{Tháng } 4; \\text{Tháng } 6; \\text{Tháng } 9; \\text{Tháng } 11\\}$.
\\item Tập hợp các tháng có $31$ ngày là: $E = \\{\\text{Tháng } 1; \\text{Tháng } 3; \\text{Tháng } 5; \\text{Tháng } 7; \\text{Tháng } 8; \\text{Tháng } 10; \\text{Tháng } 12\\}$.
\\end{itemize}
\\item Xét trong %s:
\\begin{itemize}
\\item $D \\cap H = \\{%s\\}$ gồm $%s$ tháng ($30$ ngày/tháng), tổng số ngày là $%s \\cdot 30 = %s$ (ngày).
\\item $E \\cap H = \\{%s\\}$ gồm $%s$ tháng ($31$ ngày/tháng), tổng số ngày là $%s \\cdot 31 = %s$ (ngày).
\\end{itemize}
Tổng số ngày của tất cả các tháng đó là: $%s + %s = %s$ (ngày).
\\end{enumEX}"""
        % (ten_nua,
           s_d, str(cnt_d), str(cnt_d), str(days_d),
           s_e, str(cnt_e), str(cnt_e), str(days_e),
           str(days_d), str(days_e), str(tong_ngay))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
