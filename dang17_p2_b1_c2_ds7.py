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

def bt_dang17_p2_b1_c2_ds7(self):
    # Dạng 17: Đo lường kĩ thuật và sai số cho phép trong cơ khí
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        d_chuan_int = random.randint(20, 35)
        d_chuan = '%d,5' % d_chuan_int
        pt_do = random.randint(2, 4)
        pn_do = random.randint(6, 9)
        d_do = '%d,5%d%d' % (d_chuan_int, pt_do, pn_do)
        sai_so = '0,0%d%d' % (pt_do, pn_do)
        d_loi = '%d,561' % d_chuan_int
        d_loi_lt = '%d,6' % d_chuan_int

        tikz_pic = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (5,0);\n'
            '\\coordinate (C) at (5,2);\n'
            '\\coordinate (D) at (0,2);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt, dashed] (-0.5,1)--(5.5,1);\n'
            '\\draw[<->, line width=1pt] (5.3,0)--(5.3,2) node[midway, right] {$d = %s$ mm};\n'
            '\\fill (A) circle (1pt);\n'
            '\\fill (B) circle (1pt);\n'
            '\\fill (C) circle (1pt);\n'
            '\\fill (D) circle (1pt);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}' % d_chuan
        )

        noidungcauhoi = ('''Một chi tiết máy hình trụ có đường kính thiết kế là $d = %s$ mm như hình vẽ. Khi kiểm tra một sản phẩm thực tế, thước đo điện tử hiển thị đường kính là $%s$ mm. Quy định kĩ thuật cho phép làm tròn kết quả đo với độ chính xác $0,05$ mm để nghiệm thu.%s''' % (d_chuan, d_do, tikz_pic))

        nb_da_1_d = '\\True Độ chính xác $0,05$ mm tương ứng với việc làm tròn kết quả đo đến hàng phần mười'
        nb_da_1_s = 'Độ chính xác $0,05$ mm tương ứng với việc làm tròn kết quả đo đến hàng phần trăm'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = ('''Vì $0,05$ bằng một nửa của $0,1$ nên độ chính xác $0,05$ mm tương ứng với việc làm tròn kết quả đo đến hàng phần mười.''' )

        th_da_1_d = '\\True Sau khi làm tròn với độ chính xác $0,05$ mm, đường kính đo được của sản phẩm là $%s$ mm' % d_chuan
        th_da_1_s = 'Sau khi làm tròn với độ chính xác $0,05$ mm, đường kính đo được của sản phẩm là $%d,6$ mm' % d_chuan_int
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = ('''Làm tròn số $%s$ đến hàng phần mười (chữ số hàng phần trăm là $%d < 5$) ta được $%s$ mm.''' % (d_do, pt_do, d_chuan))

        vd_da_1_d = '\\True Sai số thực tế giữa sản phẩm đo được và thiết kế là $%s$ mm, nhỏ hơn độ chính xác cho phép $0,05$ mm' % sai_so
        vd_da_1_s = 'Sai số thực tế giữa sản phẩm đo được và thiết kế lớn hơn độ chính xác cho phép $0,05$ mm'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = ('''Sai số thực tế giữa sản phẩm và thiết kế là $%s - %s = %s$ mm. Rõ ràng $%s < 0,05$.''' % (d_do, d_chuan, sai_so, sai_so))

        vdc_da_1_d = '\\True Nếu một sản phẩm khác đo được là $%s$ mm thì sau khi làm tròn với độ chính xác $0,05$ mm sẽ cho kết quả là $%s$ mm (không đạt chuẩn)' % (d_loi, d_loi_lt)
        vdc_da_1_s = 'Nếu một sản phẩm khác đo được là $%s$ mm thì sau khi làm tròn với độ chính xác $0,05$ mm vẫn đạt chuẩn thiết kế $%s$ mm' % (d_loi, d_chuan)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = ('''Làm tròn số $%s$ đến hàng phần mười (chữ số hàng phần trăm là $6 > 5$) ta được $%s$ mm $\\neq %s$ mm nên sản phẩm này không đạt chuẩn thiết kế.''' % (d_loi, d_loi_lt, d_chuan))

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
