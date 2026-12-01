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


def bt_dang4_p2_b5_c9_hh8(self):
    # Dang 4: Hinh chu nhat dong dang - tinh canh, duong cheo, ti so dien tich
    k_num = random.choice([3, 5])
    k_den = 2
    k_str = "%s,%s" % (k_num // k_den, (k_num % k_den) * 5)
    ab, bc = random.choice([(6, 8), (8, 6), (10, 24), (12, 16)])
    ac = int(math.sqrt(ab**2 + bc**2))
    mn = ab * k_num // k_den
    np_val = bc * k_num // k_den
    mp_val = ac * k_num // k_den
    mp_sai = mp_val + 4

    tabular_code = (
        "\\begin{center}\n"
        "\\begin{tabular}{|c|c|c|c|}\n"
        "\\hline\n"
        "Hình chữ nhật & Chiều rộng & Chiều dài & Đường chéo \\\\ \n"
        "\\hline\n"
        "$ABCD$ & $%s\\text{ cm}$ & $%s\\text{ cm}$ & $AC$ \\\\ \n"
        "\\hline\n"
        "$MNPQ$ & $%s\\text{ cm}$ & $NP$ & $MP$ \\\\ \n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}" % (ab, bc, mn)
    )

    noidungcauhoi = (
        "Cho hai hình chữ nhật $ABCD$ và $MNPQ$ đồng dạng với nhau theo thứ tự đỉnh tương ứng, với các kích thước cho trong bảng sau:"
        "%s" % tabular_code
    )

    nb_da_1_d = "\\True Tỉ số đồng dạng của hình chữ nhật $MNPQ$ và hình chữ nhật $ABCD$ bằng $%s$" % k_str
    nb_da_1_s = "Tỉ số đồng dạng của hình chữ nhật $MNPQ$ và hình chữ nhật $ABCD$ bằng $\\dfrac{2}{%s}$" % k_num
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1_d = "Tỉ số đồng dạng của hình chữ nhật $MNPQ$ và hình chữ nhật $ABCD$ là $k = \\dfrac{MN}{AB} = \\dfrac{%s}{%s} = %s$. Vậy phát biểu đúng." % (mn, ab, k_str)
    loigiai_nb_1_s = "Tỉ số đồng dạng của $MNPQ$ và $ABCD$ là $k = \\dfrac{MN}{AB} = \\dfrac{%s}{%s} = %s = \\dfrac{%s}{2}$, không phải $\\dfrac{2}{%s}$. Vậy phát biểu sai." % (mn, ab, k_str, k_num, k_num)

    th_da_1_d = "\\True Độ dài cạnh $NP$ bằng $%s\\text{ cm}$" % np_val
    th_da_1_s = "Độ dài cạnh $NP$ bằng $%s\\text{ cm}$" % (bc + (mn - ab))
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1_d = "Vì hai hình chữ nhật đồng dạng theo tỉ số $%s$ nên $\\dfrac{NP}{BC} = %s \\Rightarrow NP = %s \\cdot %s = %s\\text{ cm}$. Vậy phát biểu đúng." % (k_str, k_str, k_str, bc, np_val)
    loigiai_th_1_s = "Cạnh $NP$ tỉ lệ với $BC$ theo tỉ số $%s$ nên $NP = %s \\cdot %s = %s\\text{ cm}$, không phải cộng thêm hiệu cạnh. Vậy phát biểu sai." % (k_str, k_str, bc, np_val)

    vd_da_1_d = "\\True Đường chéo $MP$ có độ dài bằng $%s\\text{ cm}$" % mp_val
    vd_da_1_s = "Đường chéo $MP$ có độ dài bằng $%s\\text{ cm}$" % mp_sai
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1_d = (
        "Áp dụng định lí Pythagore cho $\\triangle ABC$ vuông tại $B$, ta có $AC = \\sqrt{AB^2 + BC^2} = \\sqrt{%s^2 + %s^2} = %s\\text{ cm}$.\\\\"
        "Do tỉ số đường chéo bằng tỉ số đồng dạng nên $MP = %s \\cdot AC = %s \\cdot %s = %s\\text{ cm}$. Vậy phát biểu đúng." % (ab, bc, ac, k_str, k_str, ac, mp_val)
    )
    loigiai_vd_1_s = "Ta có $AC = \\sqrt{%s^2 + %s^2} = %s\\text{ cm}$, suy ra $MP = %s \\cdot %s = %s\\text{ cm} \\neq %s\\text{ cm}$. Vậy phát biểu sai." % (ab, bc, ac, k_str, ac, mp_val, mp_sai)

    vdc_da_1_d = "\\True Hai hình chữ nhật bất kì có tỉ số chiều rộng và chiều dài bằng nhau thì luôn đồng dạng với nhau"
    vdc_da_1_s = "Hai hình chữ nhật bất kì luôn đồng dạng với nhau"
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1_d = "Hai hình chữ nhật đều có bốn góc vuông và nếu tỉ số chiều rộng với chiều dài bằng nhau thì tất cả các cạnh tương ứng đều tỉ lệ, do đó chúng luôn đồng dạng. Vậy phát biểu đúng."
    loigiai_vdc_1_s = "Hai hình chữ nhật bất kì có thể có tỉ số hai cạnh khác nhau (ví dụ hình $1 \\times 2$ và hình $1 \\times 5$) nên không nhất thiết đồng dạng với nhau. Vậy phát biểu sai."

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
