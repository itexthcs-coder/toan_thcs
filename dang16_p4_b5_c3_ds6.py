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

def bt_dang16_p4_b5_c3_ds6(self):
    p_ok = random.choice([40, 50])
    p_bad = random.choice([10, 15])
    an_ok = random.randint(190, 240)
    an_bad = random.randint(6, 12)
    sal_an = an_ok * p_ok + an_bad * (-p_bad)

    tot_b = random.choice([200, 220])
    b_bad = random.randint(7, 14)
    b_ok = tot_b - b_bad
    sal_b = b_ok * p_ok + b_bad * (-p_bad)
    while sal_b == sal_an:
        b_bad += 1
        b_ok = tot_b - b_bad
        sal_b = b_ok * p_ok + b_bad * (-p_bad)

    noidungcauhoi = (
        "Tại một xưởng sản xuất, mỗi sản phẩm đạt chất lượng được trả công $+%s$ nghìn đồng, mỗi sản phẩm không đạt chất lượng bị phạt $-%s$ nghìn đồng. Trong tháng vừa qua, công nhân An làm được $%s$ sản phẩm đạt chất lượng và $%s$ sản phẩm không đạt chất lượng; công nhân Bình làm tổng cộng $%s$ sản phẩm (gồm cả hai loại) và lĩnh được $%s$ nghìn đồng.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính số tiền lương thực lĩnh của công nhân An trong tháng đó.\n"
        "\\item Tìm số sản phẩm đạt chất lượng và số sản phẩm không đạt chất lượng của công nhân Bình, rồi so sánh thu nhập của hai người.\n"
        "\\end{enumEX}"
        % (p_ok, p_bad, an_ok, an_bad, tot_b, sal_b)
    )

    max_b = tot_b * p_ok
    lost_b = max_b - sal_b
    per_err = p_ok + p_bad
    cmp_ab = "An lĩnh nhiều hơn Bình" if sal_an > sal_b else "Bình lĩnh nhiều hơn An"
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tiền lương thực lĩnh của công nhân An là:\\\\"
        "$%s \\cdot %s + %s \\cdot (-%s) = %s + (%s) = %s$ (nghìn đồng).\n"
        "\\item Giả sử cả $%s$ sản phẩm của Bình đều đạt chuẩn thì lương là $%s \\cdot %s = %s$ (nghìn đồng).\\\\"
        "Mỗi sản phẩm không đạt chuẩn làm giảm đi $%s - (-%s) = %s$ (nghìn đồng) so với đạt chuẩn.\\\\"
        "Số tiền lương bị hụt của Bình là $%s - %s = %s$ (nghìn đồng), suy ra số sản phẩm không đạt của Bình là $%s : %s = %s$ (sản phẩm) và số sản phẩm đạt là $%s - %s = %s$ (sản phẩm).\\\\"
        "So sánh: %s (chênh lệch $%s$ nghìn đồng)."
        "\n\\end{enumEX}"
        % (an_ok, p_ok, an_bad, p_bad, an_ok * p_ok, -an_bad * p_bad, sal_an,
           tot_b, tot_b, p_ok, max_b, p_ok, p_bad, per_err,
           max_b, sal_b, lost_b, lost_b, per_err, b_bad, tot_b, b_bad, b_ok,
           cmp_ab, abs(sal_an - sal_b))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
