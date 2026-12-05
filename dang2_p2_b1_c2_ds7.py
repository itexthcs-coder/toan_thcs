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

def bt_dang2_p2_b1_c2_ds7(self):
    # Dạng 2: Tìm chữ số thứ n trong chu kì có 3 chữ số (Chia lấy dư)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        khong_th = random.randint(4, 9)
        digits = random.sample([1, 2, 3, 5, 6, 7, 8], 3)
        c1, c2, c3 = digits[0], digits[1], digits[2]
        chu_ki = '%d%d%d' % (c1, c2, c3)
        so_viet_gon = '0,%d(%s)' % (khong_th, chu_ki)
        khai_trien = '0,%d%s%s...' % (khong_th, chu_ki, chu_ki)
        n_pos = random.choice([40, 50, 70, 80, 100])
        rem = (n_pos - 1) % 3
        thuong = (n_pos - 1) // 3
        cs_pos = c1 if rem == 1 else (c2 if rem == 2 else c3)
        cs_sai = c3 if rem == 1 else c1
        lam_tron_4 = fmt_vn(Decimal('0.%d%d%d%d%d' % (khong_th, c1, c2, c3, c1)), '0.0001')

        tikz_tab = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|c|c|c|}\n'
            '\\hline\n'
            'Vị trí thập phân & $1$ & $2$ & $3$ & $4$ & $5$ & $6$ & $7$ \\\\ \n'
            '\\hline\n'
            'Chữ số & $%d$ & $%d$ & $%d$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}' % (khong_th, c1, c2, c3, c1, c2, c3)
        )

        noidungcauhoi = ('''Xét số thập phân vô hạn tuần hoàn $y = %s$ có bảng phân bố các chữ số đầu tiên như sau:%s''' % (so_viet_gon, tikz_tab))

        nb_da_1_d = '\\True Dạng khai triển của $y$ là $%s$' % khai_trien
        nb_da_1_s = 'Dạng khai triển của $y$ là $0,%d%d%s%s...$' % (khong_th, khong_th, chu_ki, chu_ki)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Vì $y = %s$ có chữ số $%d$ đứng trước chu kì $%s$ nên dạng khai triển của $y$ là $%s$.''' % (so_viet_gon, khong_th, chu_ki, khai_trien))

        th_da_1_d = '\\True Trong $100$ chữ số thập phân đầu tiên của $y$, chữ số $%d$ xuất hiện đúng $33$ lần' % c1
        th_da_1_s = 'Trong $100$ chữ số thập phân đầu tiên của $y$, chữ số $%d$ xuất hiện đúng $34$ lần' % c1
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Trong $100$ chữ số thập phân đầu tiên của $y$, bỏ đi chữ số đầu tiên là $%d$ thì còn lại $99$ chữ số. Vì $99 : 3 = 33$ nên có đúng $33$ chu kì $%s$ lặp lại trọn vẹn, do đó chữ số $%d$ xuất hiện đúng $33$ lần.''' % (khong_th, chu_ki, c1))

        vd_da_1_d = '\\True Chữ số thập phân thứ $%d$ của $y$ là chữ số $%d$' % (n_pos, cs_pos)
        vd_da_1_s = 'Chữ số thập phân thứ $%d$ của $y$ là chữ số $%d$' % (n_pos, cs_sai)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Bỏ đi chữ số thập phân thứ nhất là $%d$, từ vị trí thứ $2$ đến vị trí thứ $%d$ có $%d - 1 = %d$ chữ số. Ta có $%d = 3 \\cdot %d + %d$, suy ra chữ số thập phân thứ $%d$ là chữ số thứ $%d$ của chu kì $%s$, tức là chữ số $%d$.''' % (khong_th, n_pos, n_pos, n_pos - 1, n_pos - 1, thuong, rem, n_pos, rem, chu_ki, cs_pos))

        vdc_da_1_d = '\\True Làm tròn $y$ đến hàng phần chục nghìn ta được kết quả là $%s$' % lam_tron_4
        vdc_da_1_s = 'Làm tròn $y$ đến hàng phần chục nghìn ta được kết quả là $0,%d%d%d%d$' % (khong_th, c1, c2, c3 + 1)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Ta có $y = %s$. Chữ số hàng phần chục nghìn là $%d$ và chữ số đứng ngay sau nó là $%d < 5$ nên làm tròn $y$ đến hàng phần chục nghìn ta được $%s$.''' % (khai_trien, c3, c1, lam_tron_4))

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
