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

def bt_dang14_p3_b3_c1_ds7(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        co_so = random.choice([2, 3, 5])
        m0 = randint(1, 3)
        # Quy luật số mũ: m_1 = m0, m_2 = m0 + 1, m_3 = m0 + 1 + 2, ..., m_k = m0 + (k-1)*k/2
        m_list = [m0 + i * (i - 1) // 2 for i in range(1, 10)]
        target_idx = randint(7, 9)
        ans_exp = m_list[target_idx - 1]
        
        # Nội dung câu hỏi
        noidungcauhoi = ('''Cho dãy các lũy thừa của $%s$ được viết theo quy luật ở bảng sau: \\\\
    \\begin{center}
    \\begin{tabular}{|c|c|c|c|c|c|c|}
    \\hline
    Số hạng thứ $1$ & Số hạng thứ $2$ & Số hạng thứ $3$ & Số hạng thứ $4$ & Số hạng thứ $5$ & $\\dots$ & Số hạng thứ $%s$ \\\\
    \\hline
    $%s^{%s}$ & $%s^{%s}$ & $%s^{%s}$ & $%s^{%s}$ & $%s^{%s}$ & $\\dots$ & $?$ \\\\
    \\hline
    \\end{tabular}
    \\end{center}
    Hỏi số hạng thứ $%s$ của dãy có số mũ bằng bao nhiêu?'''
                        % (co_so, target_idx,
                            co_so, m_list[0], co_so, m_list[1], co_so, m_list[2], co_so, m_list[3], co_so, m_list[4],
                            target_idx))
        
        # Nội dung lời giải
        buoc_tiep = ""
        for k in range(6, target_idx + 1):
            buoc_tiep += ''' \\\\
    - Số mũ thứ $%s$ là $%s + %s = %s$.''' % (k, m_list[k - 2], k - 1, m_list[k - 1])

        loigiai = ('''Xét dãy số mũ của các lũy thừa trong bảng: $%s; \\, %s; \\, %s; \\, %s; \\, %s; \\dots$ \\\\
    Ta nhận thấy quy luật tăng của số mũ như sau: \\\\
    - Số mũ thứ $1$ là $%s$. \\\\
    - Số mũ thứ $2$ là $%s + 1 = %s$. \\\\
    - Số mũ thứ $3$ là $%s + 2 = %s$. \\\\
    - Số mũ thứ $4$ là $%s + 3 = %s$. \\\\
    - Số mũ thứ $5$ là $%s + 4 = %s$. \\\\
    Tiếp tục quy luật này:%s \\\\
    Vậy số hạng thứ $%s$ có số mũ bằng $%s$.'''
                % (m_list[0], m_list[1], m_list[2], m_list[3], m_list[4],
                    m_list[0],
                    m_list[0], m_list[1],
                    m_list[1], m_list[2],
                    m_list[2], m_list[3],
                    m_list[3], m_list[4],
                    buoc_tiep,
                    target_idx, ans_exp))
                
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(ans_exp))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')
    return content
