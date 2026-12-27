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
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang17_p4_b1_c6_ds6(self):
    # Dạng 17: Bài toán thực tế pha chế dung dịch muối theo tỉ lệ phân số bằng nhau
    p = random.choice([1, 2, 3])
    q = random.choice([8, 10, 12, 15])
    while math.gcd(p, q) != 1:
        q = 11
    k1 = random.choice([15, 20, 25])
    m1, n1 = p * k1, q * k1  # muoi1, nuoc1
    k2 = random.choice([30, 40, 50])
    while k2 == k1:
        k2 = 40
    n2 = q * k2
    m2 = p * k2
    k3 = random.choice([12, 18])
    m3, n3 = p * k3, q * k3 + 20

    noidungcauhoi = (
        'Trong phòng thí nghiệm, thầy giáo hướng dẫn pha dung dịch nước muối chuẩn bằng cách hòa tan $%s\\text{ g}$ muối tinh khiết vào $%s\\text{ g}$ nước cất (Bình $1$).\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Một học sinh muốn pha Bình $2$ dùng $%s\\text{ g}$ nước cất sao cho độ mặn bằng Bình $1$ (tức phân số $\\dfrac{\\text{lượng muối}}{\\text{lượng nước}}$ bằng nhau). Hỏi cần hòa tan bao nhiêu gam muối?\n'
        '\\item Một bạn khác pha Bình $3$ gồm $%s\\text{ g}$ muối và $%s\\text{ g}$ nước cất. Hỏi Bình $3$ có cùng độ mặn với Bình $1$ không? Nếu muốn giữ nguyên $%s\\text{ g}$ muối mà pha lại thành dung dịch chuẩn thì lượng nước cất cần dùng là bao nhiêu gam?\n'
        '\\end{enumEX}'
        % (m1, n1, n2, m3, n3, m3)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Phân số tối giản biểu thị tỉ lệ lượng muối và lượng nước của Bình $1$ là $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\\n'
        'Gọi lượng muối cần dùng cho Bình $2$ là $x$ (g). Ta có $\\dfrac{x}{%s} = \\dfrac{%s}{%s} \\Rightarrow x = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (g)}$.\\\\\n'
        'Vậy cần hòa tan $%s\\text{ g}$ muối.\n'
        '\\item Xét tích chéo giữa tỉ lệ Bình $1$ ($\\dfrac{%s}{%s}$) và Bình $3$ ($\\dfrac{%s}{%s}$):\\\\\n'
        '$%s \\cdot %s = %s \\neq %s \\cdot %s = %s$, nên Bình $3$ \\textbf{không} có cùng độ mặn với Bình $1$ (Bình $3$ nhạt hơn vì dư nước).\\\\\n'
        'Để giữ $%s\\text{ g}$ muối mà có độ mặn chuẩn, gọi lượng nước cất cần dùng là $y$ (g), ta có:\\\\\n'
        '$\\dfrac{%s}{y} = \\dfrac{%s}{%s} \\Rightarrow y = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (g)}$.\n'
        '\\end{enumEX}'
        % (m1, n1, p, q, n2, p, q, p, n2, q, m2, m2, p, q, m3, n3, p, n3, p * n3, q, m3, q * m3, m3, m3, p, q, m3, q, p, q * k3)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
