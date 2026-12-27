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

def bt_dang7_p4_b2_c5_hh6(self):
    # Dạng 7: Phân loại chữ cái in hoa theo tâm đối xứng, trục đối xứng và phân tích dãy chữ cái
    both_pool = ['H', 'I', 'O', 'X']
    center_only = ['N', 'S', 'Z']
    axis_only = ['A', 'M', 'T', 'U', 'V']
    none_pool = ['F', 'G', 'J', 'L', 'P']

    c_both = random.sample(both_pool, 3)
    c_conly = random.sample(center_only, 2)
    c_aonly = random.sample(axis_only, 2)
    c_none = random.sample(none_pool, 2)

    all_c = c_both + c_conly + c_aonly + c_none
    random.shuffle(all_c)

    # Tao 4 day chu cai:
    # 1) c_both[0] + c_both[1] + c_both[0] (co ca tam va 2 truc, v.d. HOH)
    # 2) c_conly[0] + c_both[0] + c_conly[0] (co tam, KHONG truc, v.d. SOS)
    # 3) c_aonly[0] + c_both[1] + c_aonly[0] (KHONG tam, co truc dung, v.d. MOM / TOT)
    # 4) c_conly[1] + c_both[2] + c_conly[1] (co tam, KHONG truc)
    w_both = c_both[0] + c_both[1] + c_both[0]
    w_center1 = c_conly[0] + c_both[0] + c_conly[0]
    w_axis = c_aonly[0] + c_both[1] + c_aonly[0]
    w_center2 = c_conly[1] + c_both[2] + c_conly[1]

    noidungcauhoi = (
        'Cho tập hợp gồm $9$ chữ cái in hoa viết theo nét cân đối đều nhau: $%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy phân loại $9$ chữ cái trên thành $4$ nhóm: (1) Vừa có tâm đối xứng vừa có trục đối xứng; (2) Chỉ có tâm đối xứng mà không có trục đối xứng; (3) Chỉ có trục đối xứng mà không có tâm đối xứng; (4) Không có cả tâm đối xứng lẫn trục đối xứng.\n'
        '\\item Xét bốn dãy chữ cái: $%s$, $%s$, $%s$, $%s$. Dãy chữ cái nào có tâm đối xứng? Dãy nào vừa có tâm đối xứng vừa có trục đối xứng? Hãy giải thích rõ cho từng trường hợp.\n'
        '\\end{enumEX}'
        % (', '.join(all_c), w_both, w_center1, w_axis, w_center2)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bảng phân loại $9$ chữ cái như sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|}\n'
        '\\hline\n'
        '\\textbf{Nhóm tính chất đối xứng} & \\textbf{Các chữ cái} \\\\\n'
        '\\hline\n'
        '(1) Có cả tâm đối xứng và trục đối xứng & $%s$ \\\\\n'
        '\\hline\n'
        '(2) Chỉ có tâm đối xứng, không có trục đối xứng & $%s$ \\\\\n'
        '\\hline\n'
        '(3) Chỉ có trục đối xứng, không có tâm đối xứng & $%s$ \\\\\n'
        '\\hline\n'
        '(4) Không có tâm đối xứng và không có trục đối xứng & $%s$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Xét tính đối xứng của $4$ dãy chữ cái (với tâm đối xứng ở chính giữa chữ cái thứ hai):\\\\\n'
        '- Dãy $%s$: cả ba chữ cái đều vừa có tâm đối xứng vừa có $2$ trục đối xứng nên dãy $%s$ vừa có tâm đối xứng, vừa có $2$ trục đối xứng (trục thẳng đứng qua chữ ở giữa và trục nằm ngang).\\\\\n'
        '- Dãy $%s$ và $%s$: mỗi chữ cái cấu thành đều có tâm đối xứng nên khi quay $180^\\circ$ quanh chính giữa chữ ở giữa, cả dãy chồng khít lên chính nó (có tâm đối xứng). Tuy nhiên chữ $%s$ và chữ $%s$ không có trục đối xứng nào nên hai dãy này không có trục đối xứng.\\\\\n'
        '- Dãy $%s$: chữ $%s$ chỉ có trục đối xứng thẳng đứng (không có tâm đối xứng) nên cả dãy chỉ có $1$ trục đối xứng thẳng đứng qua giữa chữ $%s$ và không có tâm đối xứng.\n'
        '\\end{enumEX}'
        % (', '.join(sorted(c_both)), ', '.join(sorted(c_conly)), ', '.join(sorted(c_aonly)), ', '.join(sorted(c_none)), w_both, w_both, w_center1, w_center2, c_conly[0], c_conly[1], w_axis, c_aonly[0], c_both[1])
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
