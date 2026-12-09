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

def bt_dang5_p4_b1_c6_ds7(self):
    # Dạng 5: Tìm x chứa lũy thừa trong tỉ lệ thức
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        co_so = random.choice([2, 3, 5])
        k = random.choice([1, 2, 3])
        p = random.choice([2, 3, 4])
        q = random.choice([2, 3])
        
        # co_so^(x + k) / (co_so^p) = (co_so^q) / 1 hoặc nhân thêm thừa số chung
        thua_so = random.choice([2, 3, 5, 7])
        mau1 = (co_so ** p) * thua_so
        tu2 = (co_so ** q) * thua_so
        
        so_mu_vp = p + q
        kq = so_mu_vp - k

        noidungcauhoi = ('''Tìm số tự nhiên $x$, biết: $\\frac{%s^{x + %s}}{%s} = \\frac{%s}{%s^%s}$.'''
                         % (co_so, k, mau1, tu2, co_so, q))

        loigiai = ('''Áp dụng tính chất cơ bản của tỉ lệ thức $\\frac{a}{b} = \\frac{c}{d} \\Rightarrow a \\cdot d = b \\cdot c$, ta có:\\*
$%s^{x + %s} \\cdot %s^%s = %s \\cdot %s$\\*
Phân tích các số ra thừa số nguyên tố (hoặc đưa về cùng cơ số $%s$):\\*
Ta thấy $\\frac{%s}{%s} = \\frac{%s^%s \\cdot %s}{%s^%s \\cdot %s} = \\frac{%s^%s}{%s^%s}$.\\*
Do đó, từ tỉ lệ thức ban đầu ta viết lại:\\*
$\\frac{%s^{x + %s}}{%s^%s} = \\frac{%s^%s}{%s^%s}$\\*
Suy ra: $%s^{x + %s} = %s^%s \\cdot %s^%s : %s^%s = %s^%s$\\*
$x + %s = %s \\Rightarrow x = %s - %s = %s$.\\*
Vậy $x = %s$.'''
                   % (co_so, k, co_so, q, mau1, tu2,
                      co_so,
                      tu2, mau1, co_so, q, thua_so, co_so, p, thua_so, co_so, q, co_so, p,
                      co_so, k, co_so, p, co_so, q, co_so, q,
                      co_so, k, co_so, p, co_so, q, co_so, q, co_so, p,
                      k, p, p, k, p - k, p - k))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
