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

def bt_dang4_p2_b1_c2_ds7(self):
    # Dạng 4: Tìm điều kiện của tham số ở tử số để phân số là số thập phân hữu hạn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        mau, ts_text, uoc_la, so_gt, tap_gt, x_chon, ps_rg, stp_kq = random.choice([
            (60, '2^2 \\cdot 3 \\cdot 5', 3, 3, '\\{3; 6; 9\\}', 3, '\\dfrac{1}{20}', '0,05'),
            (30, '2 \\cdot 3 \\cdot 5', 3, 3, '\\{3; 6; 9\\}', 6, '\\dfrac{1}{5}', '0,2'),
            (15, '3 \\cdot 5', 3, 3, '\\{3; 6; 9\\}', 3, '\\dfrac{1}{5}', '0,2')
        ])

        noidungcauhoi = ('''Cho phân số $P = \\dfrac{x}{%d}$ với $x$ là số tự nhiên có một chữ số ($1 \\le x \\le 9$).''' % mau)

        nb_da_1_d = '\\True Mẫu số $%d$ có phân tích ra thừa số nguyên tố là $%s$' % (mau, ts_text)
        nb_da_1_s = 'Mẫu số $%d$ chỉ có các ước nguyên tố là $2$ và $5$' % mau
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Phân tích mẫu số ra thừa số nguyên tố ta được $%d = %s$.''' % (mau, ts_text))

        th_da_1_d = '\\True Để $P$ viết được dưới dạng số thập phân hữu hạn thì $x$ phải chia hết cho $%d$' % uoc_la
        th_da_1_s = 'Để $P$ viết được dưới dạng số thập phân hữu hạn thì $x$ phải chia hết cho $5$'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Vì $%d = %s$ chứa thừa số nguyên tố $%d$ khác $2$ và $5$ nên để $P = \\dfrac{x}{%d}$ rút gọn về phân số tối giản có mẫu không chứa ước nguyên tố khác $2$ và $5$ thì $x$ phải chia hết cho $%d$.''' % (mau, ts_text, uoc_la, mau, uoc_la))

        vd_da_1_d = '\\True Có tất cả $%d$ giá trị của $x$ thỏa mãn để $P$ là số thập phân hữu hạn' % so_gt
        vd_da_1_s = 'Có tất cả $4$ giá trị của $x$ thỏa mãn để $P$ là số thập phân hữu hạn'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Với $1 \\le x \\le 9$ và $x$ chia hết cho $%d$, ta tìm được $x \\in %s$. Vậy có tất cả $%d$ giá trị của $x$ thỏa mãn.''' % (uoc_la, tap_gt, so_gt))

        vdc_da_1_d = '\\True Khi $x = %d$, phân số $P$ viết được dưới dạng số thập phân hữu hạn là $%s$' % (x_chon, stp_kq)
        vdc_da_1_s = 'Khi $x = %d$, số thập phân biểu diễn phân số $P$ là số thập phân vô hạn tuần hoàn' % x_chon
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Khi $x = %d$, ta có $P = \\dfrac{%d}{%d} = %s = %s$, đây là một số thập phân hữu hạn.''' % (x_chon, x_chon, mau, ps_rg, stp_kq))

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
