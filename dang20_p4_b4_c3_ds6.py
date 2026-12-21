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

def fmt_p(n):
    if n < 0:
        return "(%s)" % n
    return str(n)

def bt_dang20_p4_b4_c3_ds6(self):
    n_q = random.choice([20, 25])
    d1 = random.choice([4, 5])
    d2 = random.choice([1, 2])
    k1 = random.randint(12, n_q - 5)
    k2 = random.randint(2, 4)
    k3 = n_q - k1 - k2
    pts_a = k1 * d1 + k2 * (-d2)

    b_right = random.randint(11, n_q - 3)
    b_wrong = n_q - b_right
    pts_b = b_right * d1 + b_wrong * (-d2)
    while pts_b == pts_a:
        b_right -= 1
        b_wrong = n_q - b_right
        pts_b = b_right * d1 + b_wrong * (-d2)

    noidungcauhoi = (
        "Một cuộc thi toán gồm $%s$ câu hỏi với quy định: mỗi câu đúng được $+%s$ điểm, mỗi câu sai bị tính $-%s$ điểm, mỗi câu bỏ trống được $0$ điểm.\\\\"
        "Đội $A$ trả lời đúng $%s$ câu, sai $%s$ câu và bỏ trống số câu còn lại. Đội $B$ trả lời toàn bộ $%s$ câu (không bỏ trống câu nào) và đạt tổng cộng $%s$ điểm.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính tổng số điểm của đội $A$.\n"
        "\\item Tìm số câu trả lời đúng và số câu trả lời sai của đội $B$, rồi so sánh số điểm của hai đội.\n"
        "\\end{enumEX}"
        % (n_q, d1, d2, k1, k2, n_q, pts_b)
    )

    max_pts = n_q * d1
    lost_b = max_pts - pts_b
    per_err = d1 + d2
    cmp_ab = "Đội $A$ cao điểm hơn đội $B$" if pts_a > pts_b else "Đội $B$ cao điểm hơn đội $A$"
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Số câu đội $A$ bỏ trống là: $%s - %s - %s = %s$ (câu).\\\\"
        "Tổng số điểm của đội $A$ là:\\\\"
        "$%s \\cdot %s + %s \\cdot (-%s) + %s \\cdot 0 = %s + (%s) + 0 = %s$ (điểm).\n"
        "\\item Giả sử đội $B$ trả lời đúng cả $%s$ câu thì sẽ đạt $%s \\cdot %s = %s$ (điểm).\\\\"
        "Mỗi khi thay $1$ câu đúng thành $1$ câu sai, số điểm bị giảm đi là $%s - (-%s) = %s$ (điểm).\\\\"
        "Số điểm đội $B$ bị hụt so với điểm tối đa là $%s - (%s) = %s$ (điểm).\\\\"
        "Suy ra số câu sai của đội $B$ là $%s : %s = %s$ (câu), và số câu đúng là $%s - %s = %s$ (câu).\\\\"
        "So sánh: Đội $A$ được $%s$ điểm, đội $B$ được $%s$ điểm, nên %s (chênh lệch $%s$ điểm)."
        "\n\\end{enumEX}"
        % (n_q, k1, k2, k3,
           k1, d1, k2, d2, k3, k1 * d1, -k2 * d2, pts_a,
           n_q, n_q, d1, max_pts,
           d1, d2, per_err,
           max_pts, pts_b, lost_b,
           lost_b, per_err, b_wrong, n_q, b_wrong, b_right,
           pts_a, pts_b, cmp_ab, abs(pts_a - pts_b))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
