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

def bt_dang14_p4_b2_c10_hh7(self):
    configs = [
        (8, Decimal("6.9"), 6, 10),
        (12, Decimal("10.4"), 9, 15),
        (20, Decimal("17.3"), 15, 10),
    ]
    a1, h_d1, a2, H = random.choice(configs)
    chu_vi = 3 * a1
    sxq = chu_vi * H
    s_day1 = (Decimal(a1) * h_d1) / Decimal(2)
    s_day2 = a2 * a2
    v1 = s_day1 * Decimal(H)
    v2 = Decimal(s_day2 * H)
    stp1 = Decimal(sxq) + Decimal(2) * s_day1
    stp2 = sxq + 2 * s_day2
    hieu_v = v2 - v1

    noidungcauhoi = (
        """Cho hai hình lăng trụ đứng có cùng chiều cao $h = %s\\text{ cm}$ và có cùng chu vi đáy:
\\begin{itemize}
\\item \\textbf{Hình 1:} Hình lăng trụ đứng tam giác có đáy là tam giác đều cạnh $%s\\text{ cm}$ và đường cao của tam giác đáy đo được xấp xỉ $%s\\text{ cm}$.
\\item \\textbf{Hình 2:} Hình lăng trụ đứng tứ giác có đáy là hình vuông.
\\end{itemize}
\\begin{enumEX}[a)]{1}
\\item Tính cạnh đáy của Hình 2 và diện tích xung quanh của mỗi hình.
\\item Tính diện tích toàn phần và thể tích của mỗi hình, từ đó so sánh xem hình nào có thể tích lớn hơn và lớn hơn bao nhiêu $\\text{cm}^3$.
\\end{enumEX}"""
        % (str(H), str(a1), fmt_num(h_d1))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Chu vi đáy của Hình 1 là: $C = 3 \\cdot %s = %s\\text{ (cm)}$.\\\\
Vì Hình 2 có cùng chu vi đáy với Hình 1 và đáy là hình vuông nên cạnh hình vuông đáy của Hình 2 là:\\\\
$a_2 = %s : 4 = %s\\text{ (cm)}$.\\\\
Hai hình có cùng chu vi đáy và cùng chiều cao nên diện tích xung quanh của cả hai hình bằng nhau và bằng:\\\\
$S_{\\text{xq}} = C \\cdot h = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.
\\item \\textbf{Đối với Hình 1:}
\\begin{itemize}
\\item Diện tích đáy: $S_{\\text{đáy1}} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.
\\item Diện tích toàn phần: $S_{\\text{tp1}} = %s + 2 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.
\\item Thể tích: $V_1 = %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.
\\end{itemize}
\\textbf{Đối với Hình 2:}
\\begin{itemize}
\\item Diện tích đáy: $S_{\\text{đáy2}} = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.
\\item Diện tích toàn phần: $S_{\\text{tp2}} = %s + 2 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.
\\item Thể tích: $V_2 = %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.
\\end{itemize}
Vậy Hình 2 (đáy hình vuông) có thể tích lớn hơn Hình 1 (đáy tam giác đều) là: $%s - %s = %s\\text{ (cm}^3\\text{)}$.
\\end{enumEX}"""
        % (str(a1), str(chu_vi),
           str(chu_vi), str(a2),
           str(chu_vi), str(H), str(sxq),
           str(a1), fmt_num(h_d1), fmt_num(s_day1),
           str(sxq), fmt_num(s_day1), fmt_num(stp1),
           fmt_num(s_day1), str(H), fmt_num(v1),
           str(a2), str(a2), str(s_day2),
           str(sxq), str(s_day2), str(stp2),
           str(s_day2), str(H), fmt_num(v2),
           fmt_num(v2), fmt_num(v1), fmt_num(hieu_v))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
