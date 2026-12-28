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
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

def _fmt_mixed(f):
    f = Fraction(f)
    q = f.numerator // f.denominator
    r = f.numerator % f.denominator
    if r == 0:
        return str(q)
    return '%s\\dfrac{%s}{%s}' % (q, r, f.denominator)

def bt_dang18_p4_b5_c6_ds6(self):
    # Dạng 18 (Ứng dụng): Chuẩn bị nguyên liệu làm bánh chưng và tính số bánh gói được (6.42 mở rộng)
    while True:
        f_bean_rice = Fraction(random.choice([2, 3, 4]), random.choice([5, 7]))
        f_bean_meat = Fraction(random.choice([3, 4, 5]), random.choice([2, 3]))
        if f_bean_rice < 1 and f_bean_meat > 1 and f_bean_meat.denominator > 1:
            k = random.choice([30, 40, 50, 60])
            bean = f_bean_rice.numerator * f_bean_meat.numerator * k
            rice = int(bean / f_bean_rice)
            meat = int(bean / f_bean_meat)
            tot = rice + bean + meat
            per_cake = random.choice([300, 400, 500])
            max_cakes = tot // per_cake
            if max_cakes >= 3:
                break

    noidungcauhoi = ('''Để làm bánh chưng, người ta chuẩn bị gạo nếp, đậu xanh và thịt ba chỉ sao cho khối lượng đậu xanh bằng $%s$ khối lượng gạo nếp và bằng $%s$ khối lượng thịt ba chỉ. Hiện tại gia đình có sẵn $%s\\text{ g}$ đậu xanh.
\\begin{enumEX}[a)]{1}
\\item Tính khối lượng gạo nếp và khối lượng thịt ba chỉ cần chuẩn bị cho đúng tỉ lệ trên.
\\item Biết mỗi chiếc bánh chưng tiêu chuẩn cần $%s\\text{ g}$ hỗn hợp ba nguyên liệu trên; hỏi với lượng nguyên liệu đó có thể gói được nhiều nhất bao nhiêu chiếc bánh chưng?
\\end{enumEX}''' % (fmt_num(f_bean_rice), fmt_num(f_bean_meat), bean, per_cake))

    q_cakes = Fraction(tot, per_cake)
    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Khối lượng gạo nếp cần chuẩn bị là: $%s : %s = %s\\text{ (g)}$.\\\\
Khối lượng thịt ba chỉ cần chuẩn bị là: $%s : %s = %s\\text{ (g)}$.
\\item Tổng khối lượng cả ba nguyên liệu là: $%s + %s + %s = %s\\text{ (g)}$.\\\\
Ta có $%s : %s = %s$, vậy có thể gói được nhiều nhất $%s$ chiếc bánh chưng.
\\end{enumEX}''' % (
        bean, fmt_num(f_bean_rice), rice,
        bean, fmt_num(f_bean_meat), meat,
        rice, bean, meat, tot,
        tot, per_cake, fmt_num(q_cakes), max_cakes
    ))

    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')
