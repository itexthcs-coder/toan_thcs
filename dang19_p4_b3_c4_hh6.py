# -*- coding: utf-8 -*-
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
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        s = format((Decimal(val.numerator) / Decimal(val.denominator)).normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val)


def fmt_int(n):
    return format(int(n), ',').replace(',', '\\,')


def pack_essay(noidungcauhoi, loigiai):
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

def bt_dang19_p4_b3_c4_hh6(self):
    a = random.choice([60, 70, 80])
    b = random.choice([120, 140, 150])
    c_ben = random.choice([50, 60, 70])
    h_chan = random.choice([72, 75, 80])
    h_mat = random.choice([50, 60])
    cv_mat_cm = a + b + 2 * c_ben
    thep_4chan_cm = 4 * h_chan
    tong_thep_cm = cv_mat_cm + thep_4chan_cm
    tong_thep_m = Fraction(tong_thep_cm, 100)
    s_mat_cm2 = ((a + b) * h_mat) // 2
    s_mat_m2 = Fraction(s_mat_cm2, 10000)
    gia_go = random.choice([400, 500, 600])
    tien_go = s_mat_m2 * gia_go * 1000

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,2.0)--(4.4,2.0)--(3.4,1.3)--(1.0,1.3)--cycle;\n'
        '\\draw[line width=1pt] (0,2.0)--(0,0.4) (4.4,2.0)--(4.4,0.4) (1.0,1.3)--(1.0,0) (3.4,1.3)--(3.4,0);\n'
        '\\node[above] at (2.2,2.0) {$%s\\text{ cm}$};\n'
        '\\node[below] at (2.2,1.3) {$%s\\text{ cm}$};\n'
        '\\node[right] at (4.4,1.2) {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (b, a, h_chan)
    )

    noidungcauhoi = (
        'Một chiếc bàn khung thép có mặt bàn là hình thang cân với hai đáy lần lượt là $%s\\text{ cm}$ và $%s\\text{ cm}$, cạnh bên dài $%s\\text{ cm}$, '
        'chiều cao mặt bàn hình thang cân là $%s\\text{ cm}$ và bốn chân bàn thẳng đứng cao $%s\\text{ cm}$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính tổng độ dài thép cần dùng để làm một khung bàn nói trên theo đơn vị mét (coi mối hàn không đáng kể).\n'
        '\\item Mặt bàn được làm bằng gỗ công nghiệp có giá $%s\\,000$ đồng mỗi mét vuông. Tính diện tích mặt bàn (theo $\\text{cm}^2$ và $\\text{m}^2$) và chi phí tiền gỗ làm mặt bàn.\n'
        '\\end{enumEX}' % (b, a, c_ben, h_mat, h_chan, tikz, gia_go)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chu vi khung viền mặt bàn hình thang cân là: $%s + %s + 2 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Tổng độ dài thép làm $4$ chân bàn là: $4 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Tổng độ dài thép làm cả chiếc khung bàn là: $%s + %s = %s\\text{ (cm)} = %s\\text{ (m)}$.\n'
        '\\item Diện tích mặt bàn hình thang cân là: $S = \\dfrac{1}{2} \\cdot (%s + %s) \\cdot %s = %s\\text{ (cm}^2\\text{)} = %s\\text{ (m}^2\\text{)}$.\\\\\n'
        'Chi phí mua gỗ làm mặt bàn là: $%s \\cdot %s\\,000 = %s$ (đồng).\n'
        '\\end{enumEX}'
        % (b, a, c_ben, cv_mat_cm, h_chan, thep_4chan_cm, cv_mat_cm, thep_4chan_cm, tong_thep_cm, fmt_num(tong_thep_m),
           a, b, h_mat, s_mat_cm2, fmt_num(s_mat_m2), fmt_num(s_mat_m2), gia_go, fmt_int(tien_go))
    )
    return pack_essay(noidungcauhoi, loigiai)
