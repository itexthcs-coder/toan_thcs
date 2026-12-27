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

def bt_dang20_p4_b1_c6_ds6(self):
    # Dạng 20: Bài toán thực tế bảo vệ môi trường biển - thu gom rác thải nhựa và kiểm chứng phân số bằng nhau (TikZ)
    # Liên hệ ngữ cảnh mở đầu Bài 23: thu gom rác nhựa ở vùng biển
    tot1 = random.choice([150, 180, 200, 240])
    nhua1 = random.choice([60, 75, 80, 90])
    while nhua1 >= tot1:
        nhua1 = 60
    f1 = Fraction(nhua1, tot1)

    mul2 = random.choice([2, 3])
    tot2 = tot1 * mul2
    nhua2 = nhua1 * mul2

    tot3 = tot1 + 50
    nhua3 = nhua1 + 10
    while Fraction(nhua3, tot3) == f1:
        nhua3 += 5

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\fill[black!22] (0,0) rectangle (2.2,0.7);\n'
        '\\draw[line width=1pt] (0,0) rectangle (5.6,0.7);\n'
        '\\draw[line width=1pt] (2.2,0)--(2.2,0.7);\n'
        '\\node at (1.1,0.35) {Rác nhựa};\n'
        '\\node at (3.9,0.35) {Rác thải khác};\n'
        '\\draw[<->, thin] (0,-0.35)--(5.6,-0.35) node[midway, below] {Tổng lượng rác khu vực $1$: $%s\\text{ kg}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (tot1)
    )

    noidungcauhoi = (
        'Trong chiến dịch làm sạch bãi biển, ba đội tình nguyện thu gom rác thải tại ba khu vực với kết quả như sau: Khu vực $1$ thu được $%s\\text{ kg}$ rác thải nhựa trong tổng số $%s\\text{ kg}$ rác (như sơ đồ); Khu vực $2$ thu được $%s\\text{ kg}$ rác nhựa trong tổng số $%s\\text{ kg}$ rác; Khu vực $3$ thu được $%s\\text{ kg}$ rác nhựa trong tổng số $%s\\text{ kg}$ rác. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Viết phân số tối giản biểu thị tỉ số giữa khối lượng rác thải nhựa và tổng lượng rác thu được ở mỗi khu vực.\n'
        '\\item Hai khu vực nào có tỉ lệ rác thải nhựa bằng nhau? Giải thích bằng quy tắc bằng nhau của hai phân số và nêu nhận xét về mức độ ô nhiễm rác nhựa của ba khu vực.\n'
        '\\end{enumEX}'
        % (nhua1, tot1, nhua2, tot2, nhua3, tot3, tikz)
    )

    f3 = Fraction(nhua3, tot3)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Phân số tối giản biểu thị tỉ lệ rác thải nhựa ở từng khu vực là:\\\\\n'
        '- Khu vực $1$: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (rút gọn cho $%s$).\\\\\n'
        '- Khu vực $2$: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (rút gọn cho $%s$).\\\\\n'
        '- Khu vực $3$: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (rút gọn cho $%s$).\n'
        '\\item Khu vực $1$ và Khu vực $2$ có tỉ lệ rác thải nhựa bằng nhau vì đều rút gọn về $\\dfrac{%s}{%s}$.\\\\\n'
        'Kiểm tra theo quy tắc bằng nhau: $%s \\cdot %s = %s$ và $%s \\cdot %s = %s$, hai tích chéo bằng nhau nên $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\\n'
        'Trong khi đó $\\dfrac{%s}{%s} \\neq \\dfrac{%s}{%s}$ nên Khu vực $3$ có tỉ lệ rác thải nhựa khác với hai khu vực còn lại.\n'
        '\\end{enumEX}'
        % (nhua1, tot1, f1.numerator, f1.denominator, math.gcd(nhua1, tot1), nhua2, tot2, f1.numerator, f1.denominator, math.gcd(nhua2, tot2), nhua3, tot3, f3.numerator, f3.denominator, math.gcd(nhua3, tot3), f1.numerator, f1.denominator, nhua1, tot2, nhua1 * tot2, tot1, nhua2, tot1 * nhua2, nhua1, tot1, nhua2, tot2, f3.numerator, f3.denominator, f1.numerator, f1.denominator)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
