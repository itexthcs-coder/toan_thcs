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


def bt_dang13_p2_b5_c9_hh8(self):
    # Dang 13: Tam giac vuong ABC, duong cao AH, hinh chieu I, K tren AB, AC
    m = random.choice([1, 2])
    ab, ac, bc = 15 * m, 20 * m, 25 * m
    ah = 12 * m

    tikz_code = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (B) at (0,0);\n"
        "\\coordinate (C) at (5,0);\n"
        "\\coordinate (H) at (1.8,0);\n"
        "\\coordinate (A) at (1.8,2.4);\n"
        "\\coordinate (I) at (0.648,0.864);\n"
        "\\coordinate (K) at (2.952,1.536);\n"
        "\\coordinate (M) at (2.5,0);\n"
        "\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H) (H)--(I) (H)--(K) (I)--(K) (A)--(M);\n"
        "\\fill (A) circle (1pt) node[above] {$A$};\n"
        "\\fill (B) circle (1pt) node[below left] {$B$};\n"
        "\\fill (C) circle (1pt) node[below right] {$C$};\n"
        "\\fill (H) circle (1pt) node[below] {$H$};\n"
        "\\fill (I) circle (1pt) node[above left] {$I$};\n"
        "\\fill (K) circle (1pt) node[above right] {$K$};\n"
        "\\fill (M) circle (1pt) node[below] {$M$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Cho $\\triangle ABC$ vuông tại $A$ ($AB < AC$), đường cao $AH$. Gọi $I, K$ lần lượt là hình chiếu vuông góc của $H$ trên $AB$ và $AC$; $M$ là trung điểm của $BC$. Biết $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$ (như hình vẽ).\\"
        "%s" % (ab, ac, tikz_code)
    )

    nb_da_1_d = "\\True Tứ giác $AIHK$ là hình chữ nhật nên $IK = AH$"
    nb_da_1_s = "Tứ giác $AIHK$ là hình vuông nên $IK = AH$"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1_d = "Tứ giác $AIHK$ có $\\widehat{IAK} = \\widehat{AIH} = \\widehat{AKH} = 90^\\circ$ nên là hình chữ nhật. Hai đường chéo của hình chữ nhật bằng nhau nên $IK = AH$. Vậy phát biểu đúng."
    loigiai_nb_1_s = "Tứ giác $AIHK$ là hình chữ nhật nhưng vì $AB < AC$ nên $AI \\neq AK$, do đó $AIHK$ không phải hình vuông. Vậy phát biểu sai."

    th_da_1_d = "\\True $\\triangle AIK \\backsim \\triangle ACB$ theo trường hợp góc -- góc (g.g)"
    th_da_1_s = "$\\triangle AIK \\backsim \\triangle ABC$ theo trường hợp góc -- góc (g.g)"
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1_d = "Vì $AIHK$ là hình chữ nhật nên $\\widehat{AIK} = \\widehat{AHK}$. Mà $\\widehat{AHK} = \\widehat{ACB}$ (cùng phụ với $\\widehat{KHC}$), suy ra $\\widehat{AIK} = \\widehat{ACB}$. Kết hợp với $\\widehat{IAK} = \\widehat{CAB} = 90^\\circ$, ta có $\\triangle AIK \\backsim \\triangle ACB$ (g.g). Vậy phát biểu đúng."
    loigiai_th_1_s = "Ta chứng minh được $\\widehat{AIK} = \\widehat{ACB}$, nên đỉnh $I$ tương ứng với đỉnh $C$, tức là $\\triangle AIK \\backsim \\triangle ACB$, không phải $\\triangle ABC$. Vậy phát biểu sai."

    vd_da_1_d = "\\True Độ dài đoạn thẳng $IK$ bằng $%s\\text{ cm}$" % ah
    vd_da_1_s = "Độ dài đoạn thẳng $IK$ bằng $%s\\text{ cm}$" % (ah + 3)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1_d = "Ta có $BC = \\sqrt{AB^2 + AC^2} = \\sqrt{%s^2 + %s^2} = %s\\text{ cm}$. Từ $\\triangle AHB \\backsim \\triangle CAB$ suy ra $AH = \\dfrac{AB \\cdot AC}{BC} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ cm}$. Do đó $IK = AH = %s\\text{ cm}$. Vậy phát biểu đúng." % (ab, ac, bc, ab, ac, bc, ah, ah)
    loigiai_vd_1_s = "Ta tính được $BC = %s\\text{ cm}$ và $IK = AH = \\dfrac{AB \\cdot AC}{BC} = %s\\text{ cm}$. Vậy phát biểu sai." % (bc, ah)

    vdc_da_1_d = "\\True Đường trung tuyến $AM$ vuông góc với đường thẳng $IK$"
    vdc_da_1_s = "Đường trung tuyến $AM$ song song với đường thẳng $IK$"
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1_d = "Gọi $J$ là giao điểm của $AM$ và $IK$. Trong $\\triangle ABC$ vuông tại $A$ có trung tuyến $AM$ nên $MA = MB \\Rightarrow \\widehat{MAB} = \\widehat{B}$. Lại có $\\widehat{AIJ} = \\widehat{AIK} = \\widehat{C}$. Do đó trong $\\triangle AIJ$ có $\\widehat{AIJ} + \\widehat{IAJ} = \\widehat{C} + \\widehat{B} = 90^\\circ \\Rightarrow \\widehat{AJI} = 90^\\circ$, tức là $AM \\perp IK$. Vậy phát biểu đúng."
    loigiai_vdc_1_s = "Ta chứng minh được $\\widehat{AIJ} + \\widehat{IAJ} = \\widehat{C} + \\widehat{B} = 90^\\circ$ (với $J$ là giao điểm của $AM$ và $IK$), suy ra $AM \\perp IK$, không phải song song. Vậy phát biểu sai."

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
