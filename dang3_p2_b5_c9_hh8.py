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


def bt_dang3_p2_b5_c9_hh8(self):
    # Dang 3: Tam giac dong dang phoi canh - ti so chu vi va dien tich
    k = random.choice([2, 3, 4])
    k2 = k * k
    p_nho = random.choice([12, 15, 18, 20])
    p_lon = p_nho * k

    tikz_code = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (O) at (0,0);\n"
        "\\coordinate (M) at (2,1.2);\n"
        "\\coordinate (N) at (2.4,0);\n"
        "\\coordinate (P) at (1.8,-0.9);\n"
        "\\coordinate (M1) at (4,2.4);\n"
        "\\coordinate (N1) at (4.8,0);\n"
        "\\coordinate (P1) at (3.6,-1.8);\n"
        "\\draw[line width=1pt] (M)--(N)--(P)--cycle (M1)--(N1)--(P1)--cycle;\n"
        "\\draw[line width=1pt, dashed] (O)--(M1) (O)--(N1) (O)--(P1);\n"
        "\\fill (O) circle (1pt) node[left] {$O$};\n"
        "\\fill (M) circle (1pt) node[above] {$M$};\n"
        "\\fill (N) circle (1pt) node[above right] {$N$};\n"
        "\\fill (P) circle (1pt) node[below] {$P$};\n"
        "\\fill (M1) circle (1pt) node[above] {$M'$};\n"
        "\\fill (N1) circle (1pt) node[right] {$N'$};\n"
        "\\fill (P1) circle (1pt) node[below] {$P'$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Cho $\\triangle MNP$ có chu vi bằng $%s\\text{ cm}$ và điểm $O$ nằm bên ngoài tam giác. Trên các tia $OM, ON, OP$ lần lượt lấy các điểm $M', N', P'$ sao cho $OM' = %s \\cdot OM$, $ON' = %s \\cdot ON$ và $OP' = %s \\cdot OP$ (như hình vẽ).\\"
        "%s" % (p_nho, k, k, k, tikz_code)
    )

    nb_da_1_d = "\\True $\\triangle M'N'P'$ là hình phóng to của $\\triangle MNP$ với tỉ số $%s$" % k
    nb_da_1_s = "$\\triangle M'N'P'$ là hình thu nhỏ của $\\triangle MNP$ với tỉ số $\\dfrac{1}{%s}$" % k
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1_d = "Vì $OM' = %s \\cdot OM$, $ON' = %s \\cdot ON$, $OP' = %s \\cdot OP$ với $%s > 1$ nên $\\triangle M'N'P'$ là hình phóng to của $\\triangle MNP$ với tỉ số $%s$. Vậy phát biểu đúng." % (k, k, k, k, k)
    loigiai_nb_1_s = "Vì $OM' = %s \\cdot OM > OM$ nên $\\triangle M'N'P'$ lớn hơn $\\triangle MNP$, do đó $\\triangle M'N'P'$ là hình phóng to (không phải hình thu nhỏ) của $\\triangle MNP$. Vậy phát biểu sai." % k

    th_da_1_d = "\\True $\\triangle M'N'P' \\backsim \\triangle MNP$ theo tỉ số đồng dạng $k = %s$" % k
    th_da_1_s = "$\\triangle M'N'P' \\backsim \\triangle MNP$ theo tỉ số đồng dạng $k = \\dfrac{1}{%s}$" % k
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1_d = "Ta có $\\dfrac{M'N'}{MN} = \\dfrac{N'P'}{NP} = \\dfrac{P'M'}{PM} = \\dfrac{OM'}{OM} = %s$ nên $\\triangle M'N'P' \\backsim \\triangle MNP$ (c.c.c) theo tỉ số đồng dạng $k = %s$. Vậy phát biểu đúng." % (k, k)
    loigiai_th_1_s = "Tỉ số đồng dạng của $\\triangle M'N'P'$ và $\\triangle MNP$ là $k = \\dfrac{M'N'}{MN} = %s$, không phải $\\dfrac{1}{%s}$. Vậy phát biểu sai." % (k, k)

    vd_da_1_d = "\\True Chu vi của $\\triangle M'N'P'$ bằng $%s\\text{ cm}$" % p_lon
    vd_da_1_s = "Chu vi của $\\triangle M'N'P'$ bằng $%s\\text{ cm}$" % (p_nho * k2)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1_d = "Tỉ số chu vi của hai tam giác đồng dạng bằng tỉ số đồng dạng $k = %s$. Do đó chu vi $\\triangle M'N'P'$ bằng $%s \\cdot %s = %s\\text{ cm}$. Vậy phát biểu đúng." % (k, k, p_nho, p_lon)
    loigiai_vd_1_s = "Chu vi $\\triangle M'N'P'$ gấp $%s$ lần chu vi $\\triangle MNP$, tức là bằng $%s \\cdot %s = %s\\text{ cm} \\neq %s\\text{ cm}$. Vậy phát biểu sai." % (k, k, p_nho, p_lon, p_nho * k2)

    vdc_da_1_d = "\\True Tỉ số diện tích của $\\triangle M'N'P'$ và $\\triangle MNP$ bằng $%s$" % k2
    vdc_da_1_s = "Tỉ số diện tích của $\\triangle M'N'P'$ và $\\triangle MNP$ bằng $%s$" % k
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1_d = "Tỉ số diện tích của hai tam giác đồng dạng bằng bình phương tỉ số đồng dạng: $\\dfrac{S_{M'N'P'}}{S_{MNP}} = k^2 = %s^2 = %s$. Vậy phát biểu đúng." % (k, k2)
    loigiai_vdc_1_s = "Tỉ số diện tích phải bằng bình phương tỉ số đồng dạng, tức là $%s^2 = %s$, không phải $%s$. Vậy phát biểu sai." % (k, k2, k)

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
