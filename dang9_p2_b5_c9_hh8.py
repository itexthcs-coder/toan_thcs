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


def bt_dang9_p2_b5_c9_hh8(self):
    # Dang 9: Biet duong cao va hai hinh chieu -> chung minh tam giac dong dang c.g.c va tam giac vuong
    bh, ch, ah = random.choice([(4, 9, 6), (9, 16, 12), (2, 8, 4), (3, 12, 6)])
    bc = bh + ch
    ab_sq = ah**2 + bh**2
    ab_latex = latex(sqrt(ab_sq))
    s_abc = bc * ah // 2

    tikz_code = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (B) at (0,0);\n"
        "\\coordinate (C) at (5,0);\n"
        "\\coordinate (H) at (1.6,0);\n"
        "\\coordinate (A) at (1.6,2.3);\n"
        "\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H);\n"
        "\\draw[line width=1pt] (1.6,0.25)--(1.85,0.25)--(1.85,0);\n"
        "\\fill (A) circle (1pt) node[above] {$A$};\n"
        "\\fill (B) circle (1pt) node[below left] {$B$};\n"
        "\\fill (C) circle (1pt) node[below right] {$C$};\n"
        "\\fill (H) circle (1pt) node[below] {$H$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Cho $\\triangle ABC$ có đường cao $AH$ ($H$ nằm giữa $B$ và $C$). Biết $AH = %s\\text{ cm}$, $BH = %s\\text{ cm}$ và $CH = %s\\text{ cm}$ (như hình vẽ).\\"
        "%s" % (ah, bh, ch, tikz_code)
    )

    nb_da_1_d = "\\True Hệ thức $AH^2 = BH \\cdot CH$ thỏa mãn"
    nb_da_1_s = "Hệ thức $AH^2 = BH + CH$ thỏa mãn"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1_d = "Ta có $AH^2 = %s^2 = %s$ và $BH \\cdot CH = %s \\cdot %s = %s$. Vậy $AH^2 = BH \\cdot CH$. Phát biểu đúng." % (ah, ah**2, bh, ch, bh * ch)
    loigiai_nb_1_s = "Ta có $AH^2 = %s$, còn $BH + CH = %s + %s = %s \\neq %s$. Vậy phát biểu sai." % (ah**2, bh, ch, bc, ah**2)

    th_da_1_d = "\\True $\\triangle AHB \\backsim \\triangle CHA$ theo trường hợp cạnh -- góc -- cạnh (c.g.c)"
    th_da_1_s = "$\\triangle AHB \\backsim \\triangle CHB$ theo trường hợp cạnh -- góc -- cạnh (c.g.c)"
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1_d = "Xét $\\triangle AHB$ và $\\triangle CHA$ có $\\widehat{AHB} = \\widehat{CHA} = 90^\\circ$ và $\\dfrac{AH}{CH} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = \\dfrac{BH}{HA}$ nên $\\triangle AHB \\backsim \\triangle CHA$ (c.g.c). Vậy phát biểu đúng." % (ah, ch, bh, ah)
    loigiai_th_1_s = "Do $\\dfrac{AH}{CH} = \\dfrac{BH}{HA}$ nên $\\triangle AHB \\backsim \\triangle CHA$, không phải $\\triangle CHB$. Vậy phát biểu sai."

    vd_da_1_d = "\\True Tam giác $ABC$ vuông tại $A$"
    vd_da_1_s = "Tam giác $ABC$ là tam giác tù tại $A$"
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1_d = "Vì $\\triangle AHB \\backsim \\triangle CHA$ nên $\\widehat{HAB} = \\widehat{HCA}$. Mà trong $\\triangle AHC$ vuông tại $H$ có $\\widehat{HAC} + \\widehat{HCA} = 90^\\circ$, suy ra $\\widehat{BAC} = \\widehat{HAB} + \\widehat{HAC} = 90^\\circ$. Vậy $\\triangle ABC$ vuông tại $A$. Phát biểu đúng."
    loigiai_vd_1_s = "Từ $\\triangle AHB \\backsim \\triangle CHA$ suy ra $\\widehat{BAC} = \\widehat{HAB} + \\widehat{HAC} = \\widehat{HCA} + \\widehat{HAC} = 90^\\circ$, nên $\\triangle ABC$ vuông tại $A$. Vậy phát biểu sai."

    vdc_da_1_d = "\\True Độ dài cạnh $AB$ bằng $%s\\text{ cm}$" % ab_latex
    vdc_da_1_s = "Diện tích tam giác $ABC$ bằng $%s\\text{ cm}^2$" % (bc * ah)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1_d = "Áp dụng định lí Pythagore cho $\\triangle AHB$ vuông tại $H$, ta có $AB = \\sqrt{AH^2 + BH^2} = \\sqrt{%s^2 + %s^2} = %s\\text{ cm}$. Vậy phát biểu đúng." % (ah, bh, ab_latex)
    loigiai_vdc_1_s = "Diện tích $\\triangle ABC$ bằng $\\dfrac{1}{2} \\cdot AH \\cdot BC = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2 \\neq %s\\text{ cm}^2$. Vậy phát biểu sai." % (ah, bc, s_abc, bc * ah)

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
