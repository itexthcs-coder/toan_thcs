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

def bt_dang8_p4_b1_c6_ds7(self):
    # Dạng 8: Chứng minh tỉ lệ thức mới bằng phương pháp đặt ẩn phụ k
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        m = random.choice([2, 3, 4, 5, 6, 7])
        n = random.choice([i for i in [2, 3, 4, 5, 6, 7, 8, 9] if i != m])

        noidungcauhoi = ('''Cho tỉ lệ thức $\\frac{a}{b} = \\frac{c}{d}$ (với $b, d \\neq 0$ và các mẫu số đều khác $0$). Chứng minh rằng:\\*
$$\\frac{%sa + %sb}{%sa - %sb} = \\frac{%sc + %sd}{%sc - %sd}$$'''
                         % (m, n, m, n, m, n, m, n))

        loigiai = ('''Đặt $\\frac{a}{b} = \\frac{c}{d} = k$, suy ra $a = b \\cdot k$ và $c = d \\cdot k$.\\*
Thay $a = bk$ vào vế trái của đẳng thức cần chứng minh, ta được:\\*
$\\text{VT} = \\frac{%sa + %sb}{%sa - %sb} = \\frac{%sbk + %sb}{%sbk - %sb} = \\frac{b(%sk + %s)}{b(%sk - %s)} = \\frac{%sk + %s}{%sk - %s}$ \\quad (1).\\*
Thay $c = dk$ vào vế phải của đẳng thức cần chứng minh, ta được:\\*
$\\text{VP} = \\frac{%sc + %sd}{%sc - %sd} = \\frac{%sdk + %sd}{%sdk - %sd} = \\frac{d(%sk + %s)}{d(%sk - %s)} = \\frac{%sk + %s}{%sk - %s}$ \\quad (2).\\*
Từ (1) và (2) suy ra $\\text{VT} = \\text{VP}$, hay $\\frac{%sa + %sb}{%sa - %sb} = \\frac{%sc + %sd}{%sc - %sd}$ (điều phải chứng minh).'''
                   % (m, n, m, n, m, n, m, n, m, n, m, n, m, n, m, n,
                      m, n, m, n, m, n, m, n, m, n, m, n, m, n, m, n,
                      m, n, m, n, m, n, m, n))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
