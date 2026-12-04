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

def bt_dang7_p3_b3_c1_ds7(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        p = random.choice([2, 3, 5])
        a = random.choice([2, 3]) # p^a ở mẫu
        b = random.choice([2, 3]) # (p^b)^n
        if a == b:
            b = a + 1
        n_ans = randint(2, 7)
        c = (b - 1) * n_ans - a
        
        pa = p ** a
        pb = p ** b
        
        # Xử lý hiển thị biểu thức n + c (tránh trường hợp n + -1 hoặc n + 0)
        if c > 0:
            mu_vp = "n + %s" % c
        elif c < 0:
            mu_vp = "n - %s" % abs(c)
        else:
            mu_vp = "n"
            
        # Xử lý dòng rút gọn (b - 1)n = c + a (tránh viết 1n = ...)
        if b - 1 == 1:
            dong_cuoi = "n = %s." % n_ans
        else:
            dong_cuoi = "%sn = %s \\\\ \n$n = %s$." % (b - 1, c + a, n_ans)
        
        # Nội dung câu hỏi
        noidungcauhoi = ('''Tìm số tự nhiên $n$ biết $\\dfrac{1}{%s} \\cdot %s^n = %s^{%s}$.'''
                        % (pa, pb, p, mu_vp))
        
        # Nội dung lời giải
        loigiai = ('''Ta viết các số về dạng lũy thừa cơ số $%s$: \\\\
    $\\dfrac{1}{%s} = \\dfrac{1}{%s^{%s}}$ và $%s^n = (%s^{%s})^n = %s^{%sn}$. \\\\
    Khi đó đẳng thức trở thành: \\\\
    $\\dfrac{%s^{%sn}}{%s^{%s}} = %s^{%s}$ \\\\
    $%s^{%sn - %s} = %s^{%s}$ \\\\
    Suy ra $%sn - %s = %s$ \\\\
    $%s'''
                % (p,
                    pa, p, a, pb, p, b, p, b,
                    p, b, p, a, p, mu_vp,
                    p, b, a, p, mu_vp,
                    b, a, mu_vp,
                    dong_cuoi))
                
        # Đáp án
        dapan = '\n\\shortans[0]{$%s$}\n' % (str(n_ans))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')
    return content
