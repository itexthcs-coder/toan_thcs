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


def bt_dang7_p2_b5_c9_hh8(self):
    # Dang 7: Hai duong cheo hinh thang cat nhau tao hai tam giac dong dang
    k = random.choice([2, 3, 4])
    ab = random.choice([4, 5, 6])
    cd = ab * k
    oa = random.choice([2, 3, 4])
    oc = oa * k
    s_oab = random.choice([5, 6, 8])
    s_ocd = s_oab * (k**2)

    tikz_code = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (1,2.4);\n"
        "\\coordinate (B) at (3.4,2.4);\n"
        "\\coordinate (D) at (0,0);\n"
        "\\coordinate (C) at (5,0);\n"
        "\\coordinate (O) at (intersection of A--C and B--D);\n"
        "\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C) (B)--(D);\n"
        "\\fill (A) circle (1pt) node[above left] {$A$};\n"
        "\\fill (B) circle (1pt) node[above right] {$B$};\n"
        "\\fill (C) circle (1pt) node[below right] {$C$};\n"
        "\\fill (D) circle (1pt) node[below left] {$D$};\n"
        "\\fill (O) circle (1pt) node[above] {$O$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Cho hình thang $ABCD$ ($AB // CD$) có hai đường chéo $AC$ và $BD$ cắt nhau tại $O$. Biết $AB = %s\\text{ cm}$, $CD = %s\\text{ cm}$ và $OA = %s\\text{ cm}$ (như hình vẽ).\\"
        "%s" % (ab, cd, oa, tikz_code)
    )

    nb_da_1_d = "\\True $\\triangle OAB \\backsim \\triangle OCD$ theo trường hợp góc -- góc (g.g)"
    nb_da_1_s = "$\\triangle OAB \\backsim \\triangle ODC$ theo trường hợp góc -- góc (g.g)"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1_d = "Vì $AB // CD$ nên $\\widehat{OAB} = \\widehat{OCD}$ và $\\widehat{OBA} = \\widehat{ODC}$ (các cặp góc so le trong). Suy ra $\\triangle OAB \\backsim \\triangle OCD$ (g.g). Vậy phát biểu đúng."
    loigiai_nb_1_s = "Do $AB // CD$ nên đỉnh $A$ tương ứng với đỉnh $C$, đỉnh $B$ tương ứng với đỉnh $D$. Do đó $\\triangle OAB \\backsim \\triangle OCD$, không phải $\\triangle ODC$. Vậy phát biểu sai."

    th_da_1_d = "\\True Độ dài đoạn thẳng $OC$ bằng $%s\\text{ cm}$" % oc
    th_da_1_s = "Độ dài đoạn thẳng $OC$ bằng $%s\\text{ cm}$" % (oa + (cd - ab))
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1_d = "Từ $\\triangle OAB \\backsim \\triangle OCD$ suy ra $\\dfrac{OA}{OC} = \\dfrac{AB}{CD} = \\dfrac{%s}{%s} = \\dfrac{1}{%s} \\Rightarrow OC = %s \\cdot %s = %s\\text{ cm}$. Vậy phát biểu đúng." % (ab, cd, k, k, oa, oc)
    loigiai_th_1_s = "Ta có $\\dfrac{OA}{OC} = \\dfrac{AB}{CD} = \\dfrac{1}{%s} \\Rightarrow OC = %s \\cdot %s = %s\\text{ cm}$. Vậy phát biểu sai." % (k, k, oa, oc)

    vd_da_1_d = "\\True Tỉ số $\\dfrac{OB}{BD}$ bằng $\\dfrac{1}{%s}$" % (k + 1)
    vd_da_1_s = "Tỉ số $\\dfrac{OB}{BD}$ bằng $\\dfrac{1}{%s}$" % k
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1_d = "Ta có $\\dfrac{OB}{OD} = \\dfrac{AB}{CD} = \\dfrac{1}{%s} \\Rightarrow OD = %s \\cdot OB$. Khi đó $BD = OB + OD = OB + %s \\cdot OB = %s \\cdot OB$, nên $\\dfrac{OB}{BD} = \\dfrac{1}{%s}$. Vậy phát biểu đúng." % (k, k, k, k + 1, k + 1)
    loigiai_vd_1_s = "Tỉ số $\\dfrac{OB}{OD} = \\dfrac{1}{%s}$, còn $\\dfrac{OB}{BD} = \\dfrac{OB}{OB + OD} = \\dfrac{1}{1 + %s} = \\dfrac{1}{%s}$. Vậy phát biểu sai." % (k, k, k + 1)

    vdc_da_1_d = "\\True Nếu diện tích $\\triangle OAB$ bằng $%s\\text{ cm}^2$ thì diện tích $\\triangle OCD$ bằng $%s\\text{ cm}^2$" % (s_oab, s_ocd)
    vdc_da_1_s = "Nếu diện tích $\\triangle OAB$ bằng $%s\\text{ cm}^2$ thì diện tích $\\triangle OCD$ bằng $%s\\text{ cm}^2$" % (s_oab, s_oab * k)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1_d = "Vì $\\triangle OCD \\backsim \\triangle OAB$ theo tỉ số $%s$ nên $\\dfrac{S_{OCD}}{S_{OAB}} = %s^2 = %s \\Rightarrow S_{OCD} = %s \\cdot %s = %s\\text{ cm}^2$. Vậy phát biểu đúng." % (k, k, k**2, k**2, s_oab, s_ocd)
    loigiai_vdc_1_s = "Tỉ số diện tích bằng bình phương tỉ số đồng dạng, nên $S_{OCD} = %s^2 \\cdot %s = %s\\text{ cm}^2 \\neq %s\\text{ cm}^2$. Vậy phát biểu sai." % (k, s_oab, s_ocd, s_oab * k)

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
