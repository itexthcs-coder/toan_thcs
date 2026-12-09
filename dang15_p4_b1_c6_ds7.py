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
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang15_p4_b1_c6_ds7(self):
    # Dạng 15: Đánh giá và so sánh hai tỉ số dựa trên tính chất tỉ lệ thức
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        m = random.choice([1, 2, 3])
        n = random.choice([1, 2, 3])
        str_m = '' if m == 1 else str(m)
        str_n = '' if n == 1 else str(n)

        noidungcauhoi = ('''Cho bốn số dương $a, b, c, d$ thỏa mãn bất đẳng thức $\\frac{a}{b} < \\frac{c}{d}$. Chứng minh rằng:\\*
$$\\frac{a}{b} < \\frac{%sa + %sc}{%sb + %sd} < \\frac{c}{d}$$'''
                         % (str_m, str_n, str_m, str_n))

        loigiai = ('''Vì $a, b, c, d$ đều là các số dương nên các mẫu số $b, d$ và $(%sb + %sd)$ đều lớn hơn $0$.\\*
Từ giả thiết $\\frac{a}{b} < \\frac{c}{d}$, nhân cả hai vế với tích dương $bd > 0$, ta được: $ad < bc$ \\quad (*).\\*
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\frac{a}{b} < \\frac{%sa + %sc}{%sb + %sd}$:\\*
Nhân cả hai vế của bất đẳng thức (*) với số dương $%s$, ta được: $%sad < %sbc$.\\*
Cộng cả hai vế với $%sab$, ta có:\\*
$%sab + %sad < %sab + %sbc$\\*
$a(%sb + %sd) < b(%sa + %sc)$.\\*
Chia cả hai vế cho tích dương $b(%sb + %sd) > 0$, ta được: $\\frac{a}{b} < \\frac{%sa + %sc}{%sb + %sd}$ \\quad (1).
\\item Chứng minh $\\frac{%sa + %sc}{%sb + %sd} < \\frac{c}{d}$:\\*
Nhân cả hai vế của bất đẳng thức (*) với số dương $%s$, ta được: $%sad < %sbc$.\\*
Cộng cả hai vế với $%scd$, ta có:\\*
$%sad + %scd < %sbc + %scd$\\*
$d(%sa + %sc) < c(%sb + %sd)$.\\*
Chia cả hai vế cho tích dương $d(%sb + %sd) > 0$, ta được: $\\frac{%sa + %sc}{%sb + %sd} < \\frac{c}{d}$ \\quad (2).
\\end{enumEX}
Từ (1) và (2) suy ra $\\frac{a}{b} < \\frac{%sa + %sc}{%sb + %sd} < \\frac{c}{d}$ (điều phải chứng minh).'''
                   % (str_m, str_n,
                      str_m, str_n, str_m, str_n,
                      n, str_n, str_n,
                      str_m,
                      str_m, str_n, str_m, str_n,
                      str_m, str_n, str_m, str_n,
                      str_m, str_n, str_m, str_n, str_m, str_n,
                      str_m, str_n, str_m, str_n,
                      m, str_m, str_m,
                      str_n,
                      str_m, str_n, str_m, str_n,
                      str_m, str_n, str_m, str_n,
                      str_m, str_n, str_m, str_n, str_m, str_n,
                      str_m, str_n, str_m, str_n))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
