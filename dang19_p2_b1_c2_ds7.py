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

def bt_dang19_p2_b1_c2_ds7(self):
    # Dạng 19: Chuyển đổi đơn vị đo lường quốc tế (Inch sang Centimet)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        cm_val, tu_inch, kt_inch, lt_pm, inch_tm = random.choice([
            ('60,5', '3025', '23,818897...', '23,8', 24),
            ('68,1', '3405', '26,811023...', '26,8', 27),
            ('80,8', '4040', '31,811023...', '31,8', 32)
        ])

        tikz_pic = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (4.5,0);\n'
            '\\coordinate (C) at (4.5,2.6);\n'
            '\\coordinate (D) at (0,2.6);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt, dashed] (A)--(C) node[midway, above, sloped] {$%s$ cm};\n'
            '\\fill (A) circle (1pt);\n'
            '\\fill (B) circle (1pt);\n'
            '\\fill (C) circle (1pt);\n'
            '\\fill (D) circle (1pt);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}' % cm_val
        )

        noidungcauhoi = ('''Theo quy ước quốc tế, $1\\text{ inch} = 2,54\\text{ cm}$. Một chiếc màn hình máy tính có đường chéo thực tế đo được là $%s\\text{ cm}$ như hình vẽ.%s''' % (cm_val, tikz_pic))

        nb_da_1_d = '\\True Độ dài đường chéo màn hình tính theo đơn vị inch là một số thập phân vô hạn tuần hoàn'
        nb_da_1_s = 'Độ dài đường chéo màn hình tính theo đơn vị inch là một số thập phân hữu hạn'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Đổi sang đơn vị inch ta có $\\dfrac{%s}{2,54} = \\dfrac{%s}{127} = %s$. Vì phân số tối giản $\\dfrac{%s}{127}$ có mẫu số $127$ nguyên tố khác $2$ và $5$ nên kết quả là một số thập phân vô hạn tuần hoàn.''' % (cm_val, tu_inch, kt_inch, tu_inch))

        th_da_1_d = '\\True Nếu làm tròn kích thước inch của màn hình đến hàng phần mười, ta được kết quả là $%s\\text{ inch}$' % lt_pm
        th_da_1_s = 'Nếu làm tròn kích thước inch của màn hình đến hàng phần mười, ta được kết quả là $%d,9\\text{ inch}$' % (inch_tm - 1)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Ta có $%s$ có chữ số hàng phần mười là $8$ và chữ số hàng phần trăm là $1 < 5$ nên làm tròn đến hàng phần mười ta được $%s\\text{ inch}$.''' % (kt_inch, lt_pm))

        vd_da_1_d = '\\True Khi làm tròn kích thước màn hình này với độ chính xác $0,5\\text{ inch}$, màn hình được gọi là loại $%d\\text{ inch}$' % inch_tm
        vd_da_1_s = 'Khi làm tròn kích thước màn hình này với độ chính xác $0,5\\text{ inch}$, màn hình được gọi là loại $%d\\text{ inch}$' % (inch_tm - 1)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Độ chính xác $0,5\\text{ inch}$ tương ứng với việc làm tròn đến hàng đơn vị. Vì $%s$ có chữ số hàng phần mười là $8 > 5$ nên làm tròn đến hàng đơn vị ta được $%d\\text{ inch}$.''' % (kt_inch, inch_tm))

        vdc_da_1_d = '\\True Độ lệch giữa tên gọi thương mại ($%d\\text{ inch}$) và kích thước thực tế ($%s\\text{ inch}$) nhỏ hơn $0,5\\text{ inch}$' % (inch_tm, kt_inch)
        vdc_da_1_s = 'Độ lệch giữa tên gọi thương mại ($%d\\text{ inch}$) và kích thước thực tế ($%s\\text{ inch}$) lớn hơn $0,5\\text{ inch}$' % (inch_tm, kt_inch)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Độ lệch giữa $%d\\text{ inch}$ và kích thước thực tế $%s\\text{ inch}$ là $%d - %s \\approx 0,19\\text{ inch} < 0,5\\text{ inch}$ (đúng với tính chất của độ chính xác $0,5$).''' % (inch_tm, kt_inch, inch_tm, kt_inch))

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
