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


def bt_dang5_p2_b5_c9_hh8(self):
    # Dang 5: Thu tu dinh, canh tuong ung, goc tuong ung cua hai tam giac dong dang
    p = random.choice([2, 3])
    q = random.choice([5, 7])
    de = p * random.choice([2, 3])
    hi = de * q // p
    ik = q * random.choice([3, 4])
    ef = ik * p // q
    goc_d = random.choice([45, 50, 55])
    goc_e = random.choice([65, 70, 75])
    goc_f = 180 - goc_d - goc_e

    noidungcauhoi = (
        "Cho hai tam giác không cân thỏa mãn $\\triangle DEF \\backsim \\triangle HIK$ theo tỉ số đồng dạng $k = \\dfrac{%s}{%s}$. Biết $DE = %s\\text{ cm}$, $IK = %s\\text{ cm}$, $\\widehat{D} = %s^\\circ$ và $\\widehat{E} = %s^\\circ$." % (p, q, de, ik, goc_d, goc_e)
    )

    nb_da_1_d = "\\True $\\triangle HIK \\backsim \\triangle DEF$ theo tỉ số đồng dạng bằng $\\dfrac{%s}{%s}$" % (q, p)
    nb_da_1_s = "$\\triangle FED \\backsim \\triangle HIK$ theo tỉ số đồng dạng bằng $\\dfrac{%s}{%s}$" % (p, q)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1_d = "Vì $\\triangle DEF \\backsim \\triangle HIK$ theo tỉ số $k = \\dfrac{%s}{%s}$ nên $\\triangle HIK \\backsim \\triangle DEF$ theo tỉ số $k' = \\dfrac{1}{k} = \\dfrac{%s}{%s}$. Vậy phát biểu đúng." % (p, q, q, p)
    loigiai_nb_1_s = "Vì hai tam giác không cân nên khi đổi thứ tự đỉnh của $\\triangle DEF$ thành $\\triangle FED$ thì các đỉnh không còn tương ứng với $\\triangle HIK$ nữa. Vậy phát biểu sai."

    th_da_1_d = "\\True Độ dài cạnh $HI$ bằng $%s\\text{ cm}$" % hi
    th_da_1_s = "Độ dài cạnh $HI$ bằng $%s\\text{ cm}$" % (de + q)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1_d = "Từ $\\triangle DEF \\backsim \\triangle HIK$ suy ra $\\dfrac{DE}{HI} = \\dfrac{%s}{%s} \\Rightarrow HI = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ cm}$. Vậy phát biểu đúng." % (p, q, de, q, p, hi)
    loigiai_th_1_s = "Ta có $\\dfrac{DE}{HI} = \\dfrac{%s}{%s} \\Rightarrow HI = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ cm}$. Vậy phát biểu sai." % (p, q, de, q, p, hi)

    vd_da_1_d = "\\True Độ dài cạnh $EF$ bằng $%s\\text{ cm}$" % ef
    vd_da_1_s = "Độ dài cạnh $EF$ bằng $%s\\text{ cm}$" % (ik + p)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1_d = "Vì $EF$ và $IK$ là hai cạnh tương ứng nên $\\dfrac{EF}{IK} = \\dfrac{%s}{%s} \\Rightarrow EF = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ cm}$. Vậy phát biểu đúng." % (p, q, ik, p, q, ef)
    loigiai_vd_1_s = "Ta có $\\dfrac{EF}{IK} = \\dfrac{%s}{%s} \\Rightarrow EF = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ cm}$. Vậy phát biểu sai." % (p, q, ik, p, q, ef)

    vdc_da_1_d = "\\True Số đo góc $\\widehat{K}$ bằng $%s^\\circ$" % goc_f
    vdc_da_1_s = "Số đo góc $\\widehat{K}$ bằng $%s^\\circ$" % goc_e
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1_d = "Trong $\\triangle DEF$, ta có $\\widehat{F} = 180^\\circ - (\\widehat{D} + \\widehat{E}) = 180^\\circ - (%s^\\circ + %s^\\circ) = %s^\\circ$. Vì $\\triangle DEF \\backsim \\triangle HIK$ nên $\\widehat{K} = \\widehat{F} = %s^\\circ$. Vậy phát biểu đúng." % (goc_d, goc_e, goc_f, goc_f)
    loigiai_vdc_1_s = "Góc $\\widehat{K}$ tương ứng với góc $\\widehat{F} = 180^\\circ - (%s^\\circ + %s^\\circ) = %s^\\circ$, không bằng góc $\\widehat{E} = %s^\\circ$. Vậy phát biểu sai." % (goc_d, goc_e, goc_f, goc_e)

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
