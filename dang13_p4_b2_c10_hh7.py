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

def bt_dang13_p4_b2_c10_hh7(self):
    # Bể 1 (hộp): L1 x W1 x h_nuoc -> V_nuoc
    # Bể 2 (lăng trụ tam giác vuông): cạnh góc vuông a, b -> S_day2 = a*b/2, chiều cao bể H2
    configs = [
        (30, 20, 12, 40, 30, 25),
        (40, 25, 15, 50, 30, 28),
        (36, 20, 10, 40, 24, 20),
        (45, 20, 16, 40, 30, 30),
    ]
    L1, W1, h_nuoc, a, b, H2 = random.choice(configs)
    v_nuoc = L1 * W1 * h_nuoc
    s_day2 = Fraction(a * b, 2)
    h_moi = Fraction(v_nuoc, s_day2)
    v_be2 = s_day2 * H2
    v_trong = v_be2 - v_nuoc
    v_lit = Fraction(v_nuoc, 1000)

    noidungcauhoi = (
        """Một bể kính hình hộp chữ nhật có đáy dài $%s\\text{ cm}$, rộng $%s\\text{ cm}$, đang chứa nước có mực nước cao $%s\\text{ cm}$. Người ta đổ toàn bộ lượng nước này sang một bể kính rỗng dạng hình lăng trụ đứng tam giác có chiều cao $%s\\text{ cm}$ và đáy là tam giác vuông với hai cạnh góc vuông là $%s\\text{ cm}$ và $%s\\text{ cm}$.
\\begin{enumEX}[a)]{1}
\\item Tính thể tích nước hiện có (theo đơn vị $\\text{cm}^3$ và $\\text{lít}$).
\\item Tính chiều cao mực nước trong bể hình lăng trụ đứng và phần thể tích còn trống của bể đó.
\\end{enumEX}"""
        % (str(L1), str(W1), str(h_nuoc), str(H2), str(a), str(b))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Thể tích lượng nước có trong bể hình hộp chữ nhật là:\\\\
$V_{\\text{nước}} = %s \\cdot %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\\\
Đổi đơn vị ($1\\text{ lít} = 1\\,000\\text{ cm}^3$): $%s\\text{ cm}^3 = %s\\text{ lít}$.
\\item Diện tích mặt đáy (tam giác vuông) của bể hình lăng trụ đứng là:\\\\
$S_{\\text{đáy}} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Chiều cao mực nước trong bể hình lăng trụ đứng là:\\\\
$h_{\\text{mới}} = \\dfrac{V_{\\text{nước}}}{S_{\\text{đáy}}} = \\dfrac{%s}{%s} = %s\\text{ (cm)}$.\\\\
Vì $%s\\text{ cm} < %s\\text{ cm}$ nên nước không bị tràn ra ngoài.\\\\
Thể tích tối đa của bể hình lăng trụ đứng là: $V_{\\text{bể}} = %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\\\
Phần thể tích còn trống của bể là: $V_{\\text{trống}} = %s - %s = %s\\text{ (cm}^3\\text{)}$.
\\end{enumEX}"""
        % (str(L1), str(W1), str(h_nuoc), str(v_nuoc),
           str(v_nuoc), fmt_num(v_lit),
           str(a), str(b), fmt_num(s_day2),
           str(v_nuoc), fmt_num(s_day2), fmt_num(h_moi),
           fmt_num(h_moi), str(H2),
           fmt_num(s_day2), str(H2), fmt_num(v_be2),
           fmt_num(v_be2), str(v_nuoc), fmt_num(v_trong))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
