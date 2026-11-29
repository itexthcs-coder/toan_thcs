import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational, expand, simplify, integrate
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
import re
from math import degrees
from sympy import simplify, collect
from itertools import combinations
import itertools
import time
from datetime import datetime, timedelta


def bt_dang8_p2_b5_c9_hh8(self):
    # Dang 8: Tam giac vuong co duong cao - tinh canh huyen, hinh chieu va duong cao
    m = random.choice([1, 2, 3])
    mn, mp, np_val = 6 * m, 8 * m, 10 * m
    nk_10 = 36 * m
    nk_str = "%s,%s" % (nk_10 // 10, nk_10 % 10)
    mk_10 = 48 * m
    mk_str = "%s,%s" % (mk_10 // 10, mk_10 % 10)
    kp_10 = 64 * m
    kp_str = "%s,%s" % (kp_10 // 10, kp_10 % 10)

    tikz_code = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (N) at (0,0);\n"
        "\\coordinate (P) at (5,0);\n"
        "\\coordinate (M) at (1.8,2.4);\n"
        "\\coordinate (K) at (1.8,0);\n"
        "\\draw[line width=1pt] (M)--(N)--(P)--cycle (M)--(K);\n"
        "\\draw[line width=1pt] (1.8,0.25)--(2.05,0.25)--(2.05,0);\n"
        "\\fill (M) circle (1pt) node[above] {$M$};\n"
        "\\fill (N) circle (1pt) node[below left] {$N$};\n"
        "\\fill (P) circle (1pt) node[below right] {$P$};\n"
        "\\fill (K) circle (1pt) node[below] {$K$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Cho $\\triangle MNP$ vuông tại $M$, đường cao $MK$ ($K \\in NP$). Biết $MN = %s\\text{ cm}$ và $MP = %s\\text{ cm}$ (như hình vẽ).\\"
        "%s" % (mn, mp, tikz_code)
    )

    nb_da_1_d = "\\True Độ dài cạnh huyền $NP$ bằng $%s\\text{ cm}$" % np_val
    nb_da_1_s = "Độ dài cạnh huyền $NP$ bằng $%s\\text{ cm}$" % (mn + mp)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1_d = "Áp dụng định lí Pythagore cho $\\triangle MNP$ vuông tại $M$, ta có $NP = \\sqrt{MN^2 + MP^2} = \\sqrt{%s^2 + %s^2} = %s\\text{ cm}$. Vậy phát biểu đúng." % (mn, mp, np_val)
    loigiai_nb_1_s = "Theo định lí Pythagore, $NP = \\sqrt{%s^2 + %s^2} = %s\\text{ cm} \\neq %s\\text{ cm}$. Vậy phát biểu sai." % (mn, mp, np_val, mn + mp)

    th_da_1_d = "\\True $\\triangle KMN \\backsim \\triangle KPM$ theo tỉ số đồng dạng $\\dfrac{3}{4}$"
    th_da_1_s = "$\\triangle KMN \\backsim \\triangle KPM$ theo tỉ số đồng dạng $\\dfrac{4}{3}$"
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1_d = "Hai tam giác vuông $KMN$ và $KPM$ có $\\widehat{KMN} = \\widehat{KPM}$ (cùng phụ với $\\widehat{KMP}$) nên $\\triangle KMN \\backsim \\triangle KPM$ theo tỉ số đồng dạng $\\dfrac{MN}{MP} = \\dfrac{%s}{%s} = \\dfrac{3}{4}$. Vậy phát biểu đúng." % (mn, mp)
    loigiai_th_1_s = "Tỉ số đồng dạng của $\\triangle KMN$ và $\\triangle KPM$ là $\\dfrac{MN}{MP} = \\dfrac{%s}{%s} = \\dfrac{3}{4}$, không phải $\\dfrac{4}{3}$. Vậy phát biểu sai." % (mn, mp)

    vd_da_1_d = "\\True Độ dài đoạn thẳng $NK$ bằng $%s\\text{ cm}$" % nk_str
    vd_da_1_s = "Độ dài đoạn thẳng $NK$ bằng $%s\\text{ cm}$" % kp_str
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1_d = "Vì $\\triangle KMN \\backsim \\triangle MNP$ nên $\\dfrac{NK}{MN} = \\dfrac{MN}{NP} \\Rightarrow NK = \\dfrac{MN^2}{NP} = \\dfrac{%s^2}{%s} = %s\\text{ cm}$. Vậy phát biểu đúng." % (mn, np_val, nk_str)
    loigiai_vd_1_s = "Ta có $NK = \\dfrac{MN^2}{NP} = \\dfrac{%s^2}{%s} = %s\\text{ cm}$, còn $%s\\text{ cm}$ là độ dài của $KP$. Vậy phát biểu sai." % (mn, np_val, nk_str, kp_str)

    vdc_da_1_d = "\\True Độ dài đường cao $MK$ bằng $%s\\text{ cm}$" % mk_str
    vdc_da_1_s = "Độ dài đường cao $MK$ bằng $%s\\text{ cm}$" % (5 * m)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1_d = "Từ $\\triangle KMN \\backsim \\triangle MNP$ suy ra $\\dfrac{MK}{MP} = \\dfrac{MN}{NP} \\Rightarrow MK = \\dfrac{MN \\cdot MP}{NP} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ cm}$. Vậy phát biểu đúng." % (mn, mp, np_val, mk_str)
    loigiai_vdc_1_s = "Ta có $MK = \\dfrac{MN \\cdot MP}{NP} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ cm} \\neq %s\\text{ cm}$. Vậy phát biểu sai." % (mn, mp, np_val, mk_str, 5 * m)

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    loigiai_nb_1 = loigiai_nb_1_d if '\\True' in nb_da_1 else loigiai_nb_1_s
    loigiai_th_1 = loigiai_th_1_d if '\\True' in th_da_1 else loigiai_th_1_s
    loigiai_vd_1 = loigiai_vd_1_d if '\\True' in vd_da_1 else loigiai_vd_1_s
    loigiai_vdc_1 = loigiai_vdc_1_d if '\\True' in vdc_da_1 else loigiai_vdc_1_s

    list_nb_1 = [nb_da_1]
    list_th_1 = [th_da_1]
    list_vd_1 = [vd_da_1]
    list_vdc_1 = [vdc_da_1]

    combined_nb = list(zip(list_nb_1, [loigiai_nb_1]))
    combined_th = list(zip(list_th_1, [loigiai_th_1]))
    combined_vd = list(zip(list_vd_1, [loigiai_vd_1]))
    combined_vdc = list(zip(list_vdc_1, [loigiai_vdc_1]))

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
