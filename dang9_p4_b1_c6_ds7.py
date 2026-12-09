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

def bt_dang9_p4_b1_c6_ds7(self):
    # Dạng 9: Chứng minh tỉ lệ thức chứa lũy thừa bậc hai
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        p = random.choice([1, 2, 3, 4])
        q = random.choice([2, 3, 4, 5])
        dau = random.choice(['+', '-'])
        
        str_p = '' if p == 1 else str(p)

        noidungcauhoi = ('''Cho tỉ lệ thức $\\frac{a}{b} = \\frac{c}{d}$ (giả thiết các tỉ số đều có nghĩa). Chứng minh rằng:\\*
$$\\frac{%sa^2 %s %sc^2}{%sb^2 %s %sd^2} = \\frac{ac}{bd}$$'''
                         % (str_p, dau, q, str_p, dau, q))

        loigiai = ('''Đặt $\\frac{a}{b} = \\frac{c}{d} = k$, suy ra $a = bk$ và $c = dk$.\\*
Ta tính giá trị của vế trái:\\*
$\\text{VT} = \\frac{%sa^2 %s %sc^2}{%sb^2 %s %sd^2} = \\frac{%s(bk)^2 %s %s(dk)^2}{%sb^2 %s %sd^2} = \\frac{%sb^2k^2 %s %sd^2k^2}{%sb^2 %s %sd^2} = \\frac{k^2(%sb^2 %s %sd^2)}{%sb^2 %s %sd^2} = k^2$ \\quad (1).\\*
Ta tính giá trị của vế phải:\\*
$\\text{VP} = \\frac{ac}{bd} = \\frac{(bk) \\cdot (dk)}{bd} = \\frac{bdk^2}{bd} = k^2$ \\quad (2).\\*
Từ (1) và (2) suy ra $\\text{VT} = \\text{VP}$, vậy $\\frac{%sa^2 %s %sc^2}{%sb^2 %s %sd^2} = \\frac{ac}{bd}$ (điều phải chứng minh).'''
                   % (str_p, dau, q, str_p, dau, q, str_p, dau, q, str_p, dau, q, str_p, dau, q, str_p, dau, q, str_p, dau, q, str_p, dau, q,
                      str_p, dau, q, str_p, dau, q))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
