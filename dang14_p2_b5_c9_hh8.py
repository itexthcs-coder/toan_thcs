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


def bt_dang14_p2_b5_c9_hh8(self):
    # Dang 14: Tam giac ABC co diem M tren AC sao cho goc ABM = goc ACB -> AB^2 = AM * AC
    ab, ac = random.choice([(6, 9), (8, 12), (6, 12), (9, 12)])
    am_frac = Rational(ab**2, ac)
    mc_frac = ac - am_frac
    k_frac = Rational(ab, ac)
    k_inv_frac = Rational(ac, ab)

    tikz_code = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0,0);\n"
        "\\coordinate (C) at (5,0);\n"
        "\\coordinate (B) at (1.5,2.5);\n"
        "\\coordinate (M) at (2.2,0);\n"
        "\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(M);\n"
        "\\fill (A) circle (1pt) node[below left] {$A$};\n"
        "\\fill (B) circle (1pt) node[above] {$B$};\n"
        "\\fill (C) circle (1pt) node[below right] {$C$};\n"
        "\\fill (M) circle (1pt) node[below] {$M$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Cho $\\triangle ABC$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$. Trên cạnh $AC$ lấy điểm $M$ sao cho $\\widehat{ABM} = \\widehat{ACB}$ (như hình vẽ).\\"
        "%s" % (ab, ac, tikz_code)
    )

    nb_da_1_d = "\\True $\\triangle ABM \\backsim \\triangle ACB$ theo trường hợp góc -- góc (g.g)"
    nb_da_1_s = "$\\triangle ABM \\backsim \\triangle ABC$ theo trường hợp góc -- góc (g.g)"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1_d = "Xét $\\triangle ABM$ và $\\triangle ACB$ có góc $\\widehat{A}$ chung và $\\widehat{ABM} = \\widehat{ACB}$ (giả thiết) nên $\\triangle ABM \\backsim \\triangle ACB$ (g.g). Vậy phát biểu đúng."
    loigiai_nb_1_s = "Vì $\\widehat{ABM} = \\widehat{ACB}$ nên đỉnh $B$ của $\\triangle ABM$ tương ứng với đỉnh $C$ của $\\triangle ACB$. Do đó $\\triangle ABM \\backsim \\triangle ACB$, không phải $\\triangle ABC$. Vậy phát biểu sai."

    th_da_1_d = "\\True Độ dài đoạn thẳng $AM$ bằng $%s\\text{ cm}$" % latex(am_frac)
    th_da_1_s = "Độ dài đoạn thẳng $AM$ bằng $%s\\text{ cm}$" % (ac // 2)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1_d = "Từ $\\triangle ABM \\backsim \\triangle ACB$ suy ra $\\dfrac{AM}{AB} = \\dfrac{AB}{AC} \\Rightarrow AM = \\dfrac{AB^2}{AC} = \\dfrac{%s^2}{%s} = %s\\text{ cm}$. Vậy phát biểu đúng." % (ab, ac, latex(am_frac))
    loigiai_th_1_s = "Ta có $AM = \\dfrac{AB^2}{AC} = \\dfrac{%s^2}{%s} = %s\\text{ cm} \\neq %s\\text{ cm}$. Vậy phát biểu sai." % (ab, ac, latex(am_frac), ac // 2)

    vd_da_1_d = "\\True Tỉ số $\\dfrac{BM}{BC}$ bằng $%s$" % latex(k_frac)
    vd_da_1_s = "Tỉ số $\\dfrac{BM}{BC}$ bằng $%s$" % latex(k_inv_frac)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1_d = "Vì $\\triangle ABM \\backsim \\triangle ACB$ nên $\\dfrac{BM}{BC} = \\dfrac{AB}{AC} = \\dfrac{%s}{%s} = %s$. Vậy phát biểu đúng." % (ab, ac, latex(k_frac))
    loigiai_vd_1_s = "Tỉ số $\\dfrac{BM}{BC} = \\dfrac{AB}{AC} = %s$, không phải nghịch đảo $%s$. Vậy phát biểu sai." % (latex(k_frac), latex(k_inv_frac))

    vdc_da_1_d = "\\True Độ dài đoạn thẳng $MC$ bằng $%s\\text{ cm}$" % latex(mc_frac)
    vdc_da_1_s = "Độ dài đoạn thẳng $MC$ bằng $%s\\text{ cm}$" % latex(am_frac)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1_d = "Vì $M$ nằm trên cạnh $AC$ nên $MC = AC - AM = %s - %s = %s\\text{ cm}$. Vậy phát biểu đúng." % (ac, latex(am_frac), latex(mc_frac))
    loigiai_vdc_1_s = "Ta có $MC = AC - AM = %s - %s = %s\\text{ cm} \\neq %s\\text{ cm}$. Vậy phát biểu sai." % (ac, latex(am_frac), latex(mc_frac), latex(am_frac))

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
