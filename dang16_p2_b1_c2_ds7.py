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

def bt_dang16_p2_b1_c2_ds7(self):
    # Dạng 16: Tính toán chia đều trong đời sống (Mua sắm, chia phần)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        gia_nghin, so_ban, tu_rg, mau_rg, stp_gon, lt_nghin, tong_gop, du_tien = random.choice([
            (250, 6, 125, 3, '41,(6)', 42, 252, 2),
            (280, 6, 140, 3, '46,(6)', 47, 282, 2),
            (290, 6, 145, 3, '48,(3)', 48, 288, -2),
            (310, 6, 155, 3, '51,(6)', 52, 312, 2)
        ])
        # Dùng các bộ mà làm tròn lên (du_tien > 0) để logic nhất quán:
        gia_nghin, so_ban, tu_rg, mau_rg, stp_gon, lt_nghin, tong_gop, du_tien = random.choice([
            (250, 6, 125, 3, '41,(6)', 42, 252, 2),
            (280, 6, 140, 3, '46,(6)', 47, 282, 2),
            (310, 6, 155, 3, '51,(6)', 52, 312, 2)
        ])

        noidungcauhoi = ('''Một nhóm $%d$ bạn học sinh cùng mua chung một thùng sữa tươi có giá $%d\\, 000$ đồng và chia đều số tiền phải trả.''' % (so_ban, gia_nghin))

        nb_da_1_d = '\\True Số tiền chính xác mỗi bạn phải đóng là $\\dfrac{%d\\, 000}{%d}$ đồng' % (tu_rg, mau_rg)
        nb_da_1_s = 'Số tiền chính xác mỗi bạn phải đóng là $\\dfrac{%d\\, 000}{2}$ đồng' % tu_rg
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Chia đều $%d\\, 000$ đồng cho $%d$ bạn, mỗi bạn phải đóng $\\dfrac{%d\\, 000}{%d} = \\dfrac{%d\\, 000}{%d}$ đồng.''' % (gia_nghin, so_ban, gia_nghin, so_ban, tu_rg, mau_rg))

        th_da_1_d = '\\True Khi viết số tiền mỗi bạn phải đóng (đơn vị: nghìn đồng) dưới dạng số thập phân, ta được số thập phân vô hạn tuần hoàn $%s$' % stp_gon
        th_da_1_s = 'Khi viết số tiền mỗi bạn phải đóng (đơn vị: nghìn đồng) dưới dạng số thập phân, ta được một số thập phân hữu hạn'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Thực hiện phép chia $%d$ cho $%d$ ta được số thập phân vô hạn tuần hoàn $%s$ (nghìn đồng).''' % (tu_rg, mau_rg, stp_gon))

        vd_da_1_d = '\\True Nếu làm tròn số tiền mỗi bạn phải đóng với độ chính xác $500$ đồng (tức $0,5$ nghìn đồng), mỗi bạn cần đóng $%d\\, 000$ đồng' % lt_nghin
        vd_da_1_s = 'Nếu làm tròn số tiền mỗi bạn phải đóng với độ chính xác $500$ đồng (tức $0,5$ nghìn đồng), mỗi bạn cần đóng $%d\\, 000$ đồng' % (lt_nghin - 1)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Độ chính xác $0,5$ nghìn đồng tương ứng với việc làm tròn đến hàng đơn vị (nghìn đồng). Ta có $%s \\approx %d$ nên mỗi bạn cần đóng $%d\\, 000$ đồng.''' % (stp_gon, lt_nghin, lt_nghin))

        vdc_da_1_d = '\\True Với mức đóng $%d\\, 000$ đồng/người như trên, tổng số tiền cả nhóm góp lại dư $%d\\, 000$ đồng so với giá thùng sữa' % (lt_nghin, du_tien)
        vdc_da_1_s = 'Với mức đóng $%d\\, 000$ đồng/người như trên, tổng số tiền cả nhóm góp lại bị thiếu so với giá thùng sữa' % lt_nghin
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Tổng số tiền cả nhóm góp lại là $%d\\, 000 \\cdot %d = %d\\, 000$ đồng, dư $%d\\, 000 - %d\\, 000 = %d\\, 000$ đồng so với giá thùng sữa.''' % (lt_nghin, so_ban, tong_gop, tong_gop, gia_nghin, du_tien))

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
