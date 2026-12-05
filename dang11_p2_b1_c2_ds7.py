import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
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
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

def fmt_vn(val, places=None):
    if places is not None:
        d = Decimal(str(val)).quantize(Decimal(places), rounding=ROUND_HALF_UP)
        s = format(d, 'f')
    else:
        s = str(val)
    return s.replace('.', ',')

def bt_dang11_p2_b1_c2_ds7(self):
    # Dạng 11: Mối liên hệ giữa hàng làm tròn và độ chính xác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        hang_1, dcx_1, don_vi_1 = random.choice([
            ('hàng nghìn', '500', '1000'),
            ('hàng chục nghìn', '5000', '10000')
        ])
        hang_2, dcx_2, don_vi_2 = random.choice([
            ('hàng phần nghìn', '0,0005', '0,001'),
            ('hàng phần chục nghìn', '0,00005', '0,0001')
        ])
        nguyen = random.randint(12, 29)
        so_a = '%d,996' % nguyen
        kq_a = '%d,0' % (nguyen + 1)

        tikz_pic = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (6,0);\n'
            '\\coordinate (M) at (3,0);\n'
            '\\coordinate (P) at (2.1,0);\n'
            '\\draw[line width=1pt] (A)--(B);\n'
            '\\draw[line width=1pt] (0,0.12)--(0,-0.12) (6,0.12)--(6,-0.12);\n'
            '\\draw[line width=1pt, dashed] (3,0.15)--(3,-0.15);\n'
            '\\fill (A) circle (1pt) node[below] {$b - d$};\n'
            '\\fill (M) circle (1pt) node[below] {$b$};\n'
            '\\fill (B) circle (1pt) node[below] {$b + d$};\n'
            '\\fill (P) circle (1pt) node[above] {$a$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = ('''Khi làm tròn một số thập phân $a$ đến một hàng cho trước với độ chính xác $d$, ta thu được kết quả là $b$ như minh họa trên trục số sau:%s''' % tikz_pic)

        nb_da_1_d = '\\True Nếu $a$ được làm tròn đến %s thì độ chính xác của kết quả là $%s$' % (hang_1, dcx_1)
        nb_da_1_s = 'Nếu $a$ được làm tròn đến %s thì độ chính xác của kết quả là $%s$' % (hang_1, don_vi_1)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Khi làm tròn số đến một hàng nào đó, kết quả làm tròn có độ chính xác bằng một nửa đơn vị hàng làm tròn. Một nửa của $%s$ là $%s$.''' % (don_vi_1, dcx_1))

        th_da_1_d = '\\True Muốn kết quả làm tròn có độ chính xác là $%s$, ta phải làm tròn số $a$ đến %s' % (dcx_2, hang_2)
        th_da_1_s = 'Muốn kết quả làm tròn có độ chính xác là $%s$, ta phải làm tròn số $a$ đến hàng phần trăm' % dcx_2
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Vì $%s$ bằng một nửa của $%s$ nên để kết quả làm tròn có độ chính xác $%s$ ta phải làm tròn số $a$ đến %s.''' % (dcx_2, don_vi_2, dcx_2, hang_2))

        vd_da_1_d = '\\True Nếu làm tròn số $a = %s$ với độ chính xác $0,05$, kết quả thu được là $%s$' % (so_a, kq_a)
        vd_da_1_s = 'Nếu làm tròn số $a = %s$ với độ chính xác $0,05$, kết quả thu được là $%d,9$' % (so_a, nguyen)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Độ chính xác $0,05$ tương ứng với việc làm tròn đến hàng phần mười. Số $a = %s$ có chữ số hàng phần mười là $9$ và chữ số hàng phần trăm là $9 > 5$ nên khi làm tròn đến hàng phần mười ta được $%s$.''' % (so_a, kq_a))

        vdc_da_1_d = '\\True Khoảng cách giữa số đúng $a$ và số làm tròn $b$ luôn nhỏ hơn hoặc bằng độ chính xác $d$ cho trước'
        vdc_da_1_s = 'Khoảng cách giữa số đúng $a$ và số làm tròn $b$ luôn lớn hơn độ chính xác $d$ cho trước'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Theo định nghĩa độ chính xác của phép làm tròn, khoảng cách từ điểm $a$ đến điểm $b$ trên trục số không vượt quá một nửa đơn vị hàng làm tròn, tức là luôn nhỏ hơn hoặc bằng độ chính xác $d$ cho trước.''' )

        def count_true_answers(answers):
            return sum('\\True' in ans for ans in answers)

        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            if 1 <= count_true_answers([nb_da_1, th_da_1, vd_da_1, vdc_da_1]) <= 3:
                break

        combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
        combined_th = list(zip([th_da_1], [loigiai_th_1]))
        combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
        combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))
        random.shuffle(combined_nb)
        random.shuffle(combined_th)
        random.shuffle(combined_vd)
        random.shuffle(combined_vdc)
        shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
        shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
        shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
        shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers_nb[0]) + '}\n'
               '{' + str(shuffled_answers_th[0]) + '}\n'
               '{' + str(shuffled_answers_vd[0]) + '}\n'
               '{' + str(shuffled_answers_vdc[0]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
               '\\item ' + str(shuffled_solutions_th[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
