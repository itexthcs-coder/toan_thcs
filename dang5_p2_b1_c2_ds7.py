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

def bt_dang5_p2_b1_c2_ds7(self):
    # Dạng 5: Tìm điều kiện của mẫu số để phân số là số thập phân vô hạn tuần hoàn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        tu, m1, m2, m3, m4, stp_m2, stp_m3, stp_m4 = random.choice([
            (7, 10, 14, 15, 25, '0,5', '0,4(6)', '0,28'),
            (3, 10, 6, 15, 25, '0,5', '0,2', '0,12')
        ])
        # Dùng bộ (7, 10, 14, 15, 25) hoặc (7, 20, 14, 15, 25) để luôn duy nhất 1 giá trị m3=15
        tu, m1, m2, m3, m4, stp_m2, stp_m3, stp_m4 = random.choice([
            (7, 10, 14, 15, 25, '0,5', '0,4(6)', '0,28'),
            (7, 20, 14, 15, 25, '0,5', '0,4(6)', '0,28')
        ])

        noidungcauhoi = ('''Xét các phân số có dạng $\\dfrac{%d}{m}$, trong đó $m \\in \\{%d; %d; %d; %d\\}$.''' % (tu, m1, m2, m3, m4))

        nb_da_1_d = '\\True Với $m = %d$, phân số $\\dfrac{%d}{%d}$ viết dưới dạng số thập phân bằng $%s$' % (m4, tu, m4, stp_m4)
        nb_da_1_s = 'Với $m = %d$, phân số $\\dfrac{%d}{%d}$ viết dưới dạng số thập phân vô hạn tuần hoàn' % (m4, tu, m4)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Với $m = %d$, ta có $\\dfrac{%d}{%d} = \\dfrac{28}{100} = %s$, là số thập phân hữu hạn.''' % (m4, tu, m4, stp_m4))

        th_da_1_d = '\\True Khi $m = %d$, phân số $\\dfrac{%d}{%d}$ viết được dưới dạng số thập phân hữu hạn là $%s$' % (m2, tu, m2, stp_m2)
        th_da_1_s = 'Khi $m = %d$, phân số $\\dfrac{%d}{%d}$ viết được dưới dạng số thập phân vô hạn tuần hoàn vì $%d$ chia hết cho $%d$' % (m2, tu, m2, m2, tu)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Khi $m = %d$, phân số $\\dfrac{%d}{%d}$ chưa tối giản; rút gọn ta được $\\dfrac{%d}{%d} = \\dfrac{1}{2} = %s$ là số thập phân hữu hạn.''' % (m2, tu, m2, tu, m2, stp_m2))

        vd_da_1_d = '\\True Có duy nhất một giá trị của $m$ trong tập hợp trên để $\\dfrac{%d}{m}$ là số thập phân vô hạn tuần hoàn' % tu
        vd_da_1_s = 'Có hai giá trị của $m$ trong tập hợp trên để $\\dfrac{%d}{m}$ là số thập phân vô hạn tuần hoàn' % tu
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Trong các giá trị $m \\in \\{%d; %d; %d; %d\\}$, các phân số $\\dfrac{%d}{%d}$, $\\dfrac{%d}{%d} = \\dfrac{1}{2}$ và $\\dfrac{%d}{%d}$ đều có mẫu sau rút gọn không chứa ước nguyên tố khác $2$ và $5$ nên là số thập phân hữu hạn. Chỉ có duy nhất $m = %d$ cho phân số tối giản $\\dfrac{%d}{%d}$ có mẫu $15 = 3 \\cdot 5$ chứa ước nguyên tố $3$ nên là số thập phân vô hạn tuần hoàn.''' % (m1, m2, m3, m4, tu, m1, tu, m2, tu, m4, m3, tu, m3))

        vdc_da_1_d = '\\True Với $m = %d$, kết quả phép chia $%d$ cho $%d$ viết gọn là $%s$' % (m3, tu, m3, stp_m3)
        vdc_da_1_s = 'Với $m = %d$, kết quả phép chia $%d$ cho $%d$ viết gọn là $0,(46)$' % (m3, tu, m3)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Thực hiện phép chia $%d$ cho $%d$ ta được $0,4666... = %s$ (chu kì là $6$).''' % (tu, m3, stp_m3))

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
