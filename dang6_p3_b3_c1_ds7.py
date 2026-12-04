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

def bt_dang6_p3_b3_c1_ds7(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        co_so, dec_str = random.choice([(4, '0,25'), (5, '0,2'), (2, '0,5'), (10, '0,1')])
        n = randint(6, 12)
        p, q = random.choice([(3, 2), (2, 3), (4, 3), (5, 2)])
        p2 = p ** 2
        q2 = q ** 2
        
        # Xét tính chẵn lẻ của n để tính kết quả và câu kết luận
        if n % 2 == 0:
            kq = co_so
            ket_luan = '''Vì $%s$ là số chẵn nên $(-1)^{%s} = 1$. Do đó $B = 1 \\cdot %s = %s$.''' % (n, n, co_so, kq)
        else:
            kq = -co_so
            ket_luan = '''Vì $%s$ là số lẻ nên $(-1)^{%s} = -1$. Do đó $B = (-1) \\cdot %s = %s$.''' % (n, n, co_so, kq)
        
        # Nội dung câu hỏi
        noidungcauhoi = ('''Tính giá trị của biểu thức $B = (-%s)^{%s} \\cdot %s^{%s} + \\left(-\\dfrac{1}{2}\\right)^0 - \\left(\\dfrac{%s}{%s}\\right)^2 : \\dfrac{%s}{%s}$.'''
                        % (dec_str, n, co_so, n + 1, p, q, p2, q2))
        
        # Nội dung lời giải
        loigiai = ('''Áp dụng các quy tắc tính lũy thừa của số hữu tỉ, ta có: \\\\
    $B = (-%s)^{%s} \\cdot %s^{%s} \\cdot %s + 1 - \\dfrac{%s}{%s} : \\dfrac{%s}{%s}$ \\\\
    $B = (-%s \\cdot %s)^{%s} \\cdot %s + 1 - 1$ \\\\
    $B = (-1)^{%s} \\cdot %s + 0$ \\\\
    %s'''
                % (dec_str, n, co_so, n, co_so, p2, q2, p2, q2,
                    dec_str, co_so, n, co_so,
                    n, co_so,
                    ket_luan))
                
        # Đáp án
        dapan = '\n\\shortans[0]{$%s$}\n' % (str(kq))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')
    return content
